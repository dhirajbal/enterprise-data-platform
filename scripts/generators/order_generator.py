import random
from faker import Faker
import pandas as pd
from datetime import date
from typing import Union

fake = Faker()

def _normalize_date(date_input: Union[str, date]) -> str:
    """Convert date object or string to YYYY-MM-DD string format."""
    if isinstance(date_input, str):
        return date_input
    elif isinstance(date_input, date):
        return date_input.strftime("%Y-%m-%d")
    else:
        raise TypeError(f"Expected str or date, got {type(date_input)}")

STATUSES = ["PLACED", "SHIPPED", "DELIVERED", "CANCELLED"]


def generate_orders(customers, start_id, count):
    """Legacy function for backward compatibility."""
    rows = []

    for oid in range(start_id, start_id + count):

        rows.append(
            {
                "order_id": oid,
                "customer_id": random.choice(customers["customer_id"]),
                "order_date": fake.date_between("-1y", "today"),
                "status": random.choice(STATUSES),
            }
        )

    return pd.DataFrame(rows)


def generate_orders_for_date(state_manager, customer_ids: list, count: int, 
                             date_input: Union[str, date], bad_data_injector=None) -> pd.DataFrame:
    """Generate orders for a specific date.
    
    Args:
        state_manager: State manager instance for tracking IDs
        customer_ids: List of valid customer IDs to reference
        count: Number of orders to generate
        date_input: Date string (YYYY-MM-DD) or date object
        bad_data_injector: Optional BadDataInjector instance
    
    Returns:
        DataFrame with order records
    """
    date = _normalize_date(date_input)
    if not customer_ids:
        return pd.DataFrame()
    
    rows = []
    
    for _ in range(count):
        order_id = state_manager.get_next_id("order")
        
        rows.append({
            "order_id": order_id,
            "customer_id": random.choice(customer_ids),
            "store_id": random.randint(1, 100),  # TODO: Get from state manager
            "order_date": date,
            "total_amount": round(random.uniform(10, 5000), 2),
            "status": random.choice(STATUSES)
        })
    
    df = pd.DataFrame(rows)
    
    if bad_data_injector and not df.empty:
        df = bad_data_injector.inject_nulls(df, ["status"])
    
    return df
