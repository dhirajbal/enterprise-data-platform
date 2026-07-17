from faker import Faker
import pandas as pd
import random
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


def generate_stores(state_manager, count: int, date_input: Union[str, date]) -> pd.DataFrame:
    """Generate stores (master data).
    
    Args:
        state_manager: State manager instance for tracking IDs
        count: Number of stores to generate
        date_input: Date string (YYYY-MM-DD) or date object
    
    Returns:
        DataFrame with store records
    """
    date = _normalize_date(date_input)
    rows = []
    
    for _ in range(count):
        store_id = state_manager.get_next_id("store")
        
        rows.append({
            "store_id": store_id,
            "store_name": f"{fake.company()} {random.choice(['Store', 'Shop', 'Market'])}",
            "city": fake.city(),
            "state": fake.state(),
            "country": fake.country(),
            "manager": fake.name(),
            "phone": fake.phone_number(),
            "created_at": date
        })
    
    return pd.DataFrame(rows)


def generate_stores_initial(state_manager, config: dict, date_input: Union[str, date]) -> pd.DataFrame:
    """Generate initial set of stores (called once at setup).
    
    Args:
        state_manager: State manager instance
        config: Configuration dict with 'stores' key
        date_input: Date string (YYYY-MM-DD) or date object
    
    Returns:
        DataFrame with initial store records
    """
    store_config = config.get("stores", {})
    initial_count = store_config.get("initial", 100)
    
    return generate_stores(state_manager, initial_count, date_input)
