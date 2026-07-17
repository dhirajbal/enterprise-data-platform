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


CATEGORIES = [
    "Electronics",
    "Clothing",
    "Home",
    "Sports",
    "Books",
    "Beauty",
    "Toys",
]


def generate_products(start_id, count):
    """Legacy function for backward compatibility."""
    rows = []

    for pid in range(start_id, start_id + count):

        price = round(random.uniform(10, 3000), 2)

        rows.append(
            {
                "product_id": pid,
                "product_name": fake.word().title(),
                "category": random.choice(CATEGORIES),
                "price": price,
                "cost": round(price * random.uniform(0.5, 0.8), 2),
                "created_at": fake.date_between("-2y", "today"),
            }
        )

    return pd.DataFrame(rows)


def generate_new_products(
    state_manager, count: int, date_input: Union[str, date]
) -> pd.DataFrame:
    """Generate new products for a specific date.

    Args:
        state_manager: State manager instance for tracking IDs
        count: Number of new products to generate
        date_input: Date string (YYYY-MM-DD) or date object

    Returns:
        DataFrame with new product records
    """
    date = _normalize_date(date_input)
    rows = []

    for _ in range(count):
        product_id = state_manager.get_next_id("product")
        price = round(random.uniform(10, 3000), 2)

        rows.append(
            {
                "product_id": product_id,
                "product_name": fake.word().title(),
                "category": random.choice(CATEGORIES),
                "price": price,
                "cost": round(price * random.uniform(0.5, 0.8), 2),
                "created_at": date,
                "is_active": True,
            }
        )

    return pd.DataFrame(rows)


def generate_products_initial(state_manager, config: dict, date: str) -> pd.DataFrame:
    """Generate initial set of products (called once at setup).

    Args:
        state_manager: State manager instance
        config: Configuration dict with 'products' key
        date: Date string

    Returns:
        DataFrame with initial product records
    """
    product_config = config.get("products", {})
    initial_count = product_config.get("initial", 1000)

    return generate_new_products(state_manager, initial_count, date)


def generate_products_for_date(
    state_manager, config: dict, date_input: Union[str, date]
) -> pd.DataFrame:
    """Generate products for a specific date (typically new ones).

    Args:
        state_manager: State manager instance
        config: Configuration dict with 'products' key containing 'daily' count
        date_input: Date string (YYYY-MM-DD) or date object

    Returns:
        DataFrame with product records for the date
    """
    product_config = config.get("products", {})
    daily_count = product_config.get("daily", 5)

    return generate_new_products(state_manager, daily_count, date_input)
