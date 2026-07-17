"""
Simulation engine for generating complete day's worth of related data files.
Orchestrates the entire data generation pipeline with date partitioning.
"""

from pathlib import Path
from datetime import datetime
import random
import numpy as np
from faker import Faker
import pandas as pd

from generators.customer_generator import (
    generate_customers_for_date,
    generate_new_customers
)
from generators.product_generator import (
    generate_products_initial,
    generate_products_for_date
)
from generators.order_generator import generate_orders_for_date
from generators.order_item_generator import generate_order_items_for_orders
from generators.stores import generate_stores_initial
from generators.employees import generate_employees_initial

from utils.config import load_config
from utils.file_writer import write_parquet_by_date
from utils.data_quality import BadDataInjector
from utils.date_utils import date_range, get_date_partition_path, date_path_exists

from state.state_manager import StateManager


class SimulationEngine:
    """Orchestrates data generation for date partitions."""
    
    def __init__(self, config: dict, raw_data_dir: str = None):
        """Initialize the simulation engine.
        
        Args:
            config: Configuration dictionary
            raw_data_dir: Base directory for raw data output. If None, uses Docker or local default.
        """
        self.config = config
        
        # Determine data directory (prefer Docker path if available)
        if raw_data_dir is None:
            docker_dir = Path("/opt/airflow/data/raw")
            local_dir = Path(__file__).parent.parent.parent / "data" / "raw"
            
            # Check if running in Docker by looking for /opt/airflow
            is_docker = Path("/opt/airflow").exists()
            raw_data_dir = str(docker_dir) if is_docker else str(local_dir)
        
        self.raw_data_dir = Path(raw_data_dir)
        self.state_manager = StateManager()
        
        # Initialize bad data injector
        bad_data_config = config.get("bad_data", {})
        self.bad_data_injector = BadDataInjector(bad_data_config)
        
        # Set seeds for reproducibility
        seed = config.get("seed", 42)
        random.seed(seed)
        np.random.seed(seed)
        Faker.seed(seed)
        
        # Setup data directories
        self.customer_dir = self.raw_data_dir / "customers"
        self.product_dir = self.raw_data_dir / "products"
        self.order_dir = self.raw_data_dir / "orders"
        self.order_item_dir = self.raw_data_dir / "order_items"
        self.store_dir = self.raw_data_dir / "stores"
        self.employee_dir = self.raw_data_dir / "employees"
    
    def setup_initial_data(self):
        """Generate and save initial master data (stores, employees, products, customers).
        
        This should be called once at setup. Creates YYYY/MM/DD partition structure.
        
        Example output structure:
            /data/raw/stores/2025/01/01/stores.parquet
            /data/raw/employees/2025/01/01/employees.parquet
            /data/raw/products/2025/01/01/products.parquet
            /data/raw/customers/2025/01/01/customers.parquet
        """
        start_date = self.config.get("start_date", "2025-01-01")
        
        print(f"[SETUP] Generating initial master data for {start_date}")
        
        # Generate stores
        stores_df = generate_stores_initial(self.state_manager, self.config, start_date)
        write_parquet_by_date(stores_df, self.store_dir, start_date, "stores.parquet")
        print(f"  ✓ Generated {len(stores_df)} stores")
        
        # Generate employees
        employees_df = generate_employees_initial(self.state_manager, self.config, start_date)
        write_parquet_by_date(employees_df, self.employee_dir, start_date, "employees.parquet")
        print(f"  ✓ Generated {len(employees_df)} employees")
        
        # Generate initial products
        products_df = generate_products_initial(self.state_manager, self.config, start_date)
        write_parquet_by_date(products_df, self.product_dir, start_date, "products.parquet")
        print(f"  ✓ Generated {len(products_df)} initial products")
        
        # Generate initial customers
        customers_config = self.config.get("customers", {})
        initial_customers = customers_config.get("initial", 10000)
        customers_df = generate_new_customers(self.state_manager, initial_customers, start_date)
        write_parquet_by_date(customers_df, self.customer_dir, start_date, "customers.parquet")
        print(f"  ✓ Generated {len(customers_df)} initial customers")
        
        self.state_manager.set_last_process_date(start_date)
        self.state_manager.save()
    
    def generate_day(self, date: str):
        """Generate all data files for a single day in YYYY/MM/DD partition structure.
        
        Args:
            date: Date string in YYYY-MM-DD format
        
        Example output structure:
            /data/raw/customers/2025/01/15/customers.parquet
            /data/raw/products/2025/01/15/products.parquet
            /data/raw/orders/2025/01/15/orders.parquet
            /data/raw/order_items/2025/01/15/order_items.parquet
        """
        print(f"\n[{date}] Generating data...")
        
        # Generate customers (new, updated, inactive)
        customers_df = generate_customers_for_date(
            self.state_manager,
            self.config,
            date,
            self.bad_data_injector
        )
        write_parquet_by_date(customers_df, self.customer_dir, date, "customers.parquet")
        print(f"  ✓ Customers: {len(customers_df)} records")
        
        # Generate new products
        products_df = generate_products_for_date(self.state_manager, self.config, date)
        if not products_df.empty:
            write_parquet_by_date(products_df, self.product_dir, date, "products.parquet")
        print(f"  ✓ Products: {len(products_df)} records")
        
        # Generate orders
        active_customers = self.state_manager.get_active_customers()
        orders_config = self.config.get("orders", {})
        order_count = orders_config.get("daily", 2000)
        
        orders_df = generate_orders_for_date(
            self.state_manager,
            active_customers,
            order_count,
            date,
            self.bad_data_injector
        )
        write_parquet_by_date(orders_df, self.order_dir, date, "orders.parquet")
        print(f"  ✓ Orders: {len(orders_df)} records")
        
        # Generate order items
        all_product_ids = list(range(1, self.state_manager.get_last_id("product") + 1))
        order_items_df = generate_order_items_for_orders(
            self.state_manager,
            orders_df,
            all_product_ids
        )
        write_parquet_by_date(order_items_df, self.order_item_dir, date, "order_items.parquet")
        print(f"  ✓ Order Items: {len(order_items_df)} records")
        
        self.state_manager.set_last_process_date(date)
        self.state_manager.save()
    
    def generate_date_range(self, start_date: str = None, days: int = None):
        """Generate data for a date range.
        
        Args:
            start_date: Starting date (YYYY-MM-DD). Defaults to config start_date.
            days: Number of days to generate. Defaults to config days.
        """
        if start_date is None:
            start_date = self.config.get("start_date", "2025-01-01")
        if days is None:
            days = self.config.get("days", 30)
        
        print(f"\n{'='*60}")
        print(f"Generating {days} days of data starting from {start_date}")
        print(f"{'='*60}")
        
        dates = date_range(start_date, days)
        
        for date in dates:
            self.generate_day(date)
        
        print(f"\n{'='*60}")
        print(f"✓ Data generation completed!")
        print(f"{'='*60}\n")
    
    def generate_incremental(self):
        """Generate data from the last processed date to today."""
        last_date = self.state_manager.get_last_process_date()
        
        if last_date is None:
            print("No previous process date found. Running setup...")
            self.setup_initial_data()
            last_date = self.config.get("start_date", "2025-01-01")
        
        # TODO: Calculate days from last_date to today and generate
        print(f"Incremental generation from {last_date}")
    
    def get_state(self):
        """Get current simulation state."""
        return {
            "last_customer_id": self.state_manager.get_last_id("customer"),
            "last_product_id": self.state_manager.get_last_id("product"),
            "last_order_id": self.state_manager.get_last_id("order"),
            "last_process_date": self.state_manager.get_last_process_date(),
            "active_customers": len(self.state_manager.get_active_customers()),
            "total_customers": len(self.state_manager.get_all_customers())
        }
