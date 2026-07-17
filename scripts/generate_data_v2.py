"""
Main entry point for date-wise data generation.
Generates complete day's worth of related data files with partitioning by date.

Usage:
  Local: python scripts/generate_data_v2.py
  Docker: docker compose exec airflow-webserver python /opt/airflow/scripts/generate_data_v2.py
"""

from pathlib import Path
import sys
import os

# Add scripts directory to path for imports
script_dir = Path(__file__).parent
sys.path.insert(0, str(script_dir))

# Change to script directory to ensure relative imports work
os.chdir(script_dir)

from utils.config import load_config  # noqa: E402
from generators.simulation_engine import SimulationEngine  # noqa: E402



def main():
    """Main execution function."""
    print("="*60)
    print("Data Generation Pipeline - Date-Wise Partitioning")
    print("="*60 + "\n")
    
    try:
        # Load configuration
        config = load_config()
        print("✓ Configuration loaded successfully")
        print(f"  Start Date: {config.get('start_date')}")
        print(f"  Duration: {config.get('days')} days")
        print(f"  Initial Customers: {config.get('customers', {}).get('initial', 10000)}")
        print(f"  Daily Customers: {config.get('customers', {}).get('daily', 100)}")
        print(f"  Daily Orders: {config.get('orders', {}).get('daily', 2000)}\n")
        
        # Initialize simulation engine (auto-detects Docker vs local paths)
        engine = SimulationEngine(config)
        print("✓ Simulation engine initialized")
        print(f"  Data directory: {engine.raw_data_dir}")
        print("  Partition structure: YYYY/MM/DD\n")
        
        # Generate initial setup data (master data)
        print("Step 1: Generating initial master data...")
        engine.setup_initial_data()
        
        # Generate daily data
        print("\nStep 2: Generating daily transactional data...")
        engine.generate_date_range()
        
        # Print final state
        state = engine.get_state()
        print("\n" + "="*60)
        print("Data Generation Complete - Final State:")
        print("="*60)
        print(f"  Total Customers: {state['total_customers']}")
        print(f"  Active Customers: {state['active_customers']}")
        print(f"  Total Products: {state['last_product_id']}")
        print(f"  Total Orders: {state['last_order_id']}")
        print(f"  Last Process Date: {state['last_process_date']}")
        print("="*60 + "\n")
        
        return 0
        
    except Exception as e:
        print(f"\n{'='*60}")
        print("❌ Error during data generation:")
        print(f"{'='*60}")
        print(f"{str(e)}\n")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
