from faker import Faker
import pandas as pd
import random
from datetime import datetime, date
from typing import List, Union

fake = Faker()


def _normalize_date(date_input: Union[str, date]) -> str:
    """Convert date object or string to YYYY-MM-DD string format."""
    if isinstance(date_input, str):
        return date_input
    elif isinstance(date_input, date):
        return date_input.strftime("%Y-%m-%d")
    elif isinstance(date_input, datetime):
        return date_input.strftime("%Y-%m-%d")
    else:
        raise TypeError(f"Expected str or date, got {type(date_input)}")


def generate_new_customers(
    state_manager, count: int, date_input: Union[str, date]
) -> pd.DataFrame:
    """Generate new customers for a specific date."""
    date = _normalize_date(date_input)
    rows = []

    for _ in range(count):
        customer_id = state_manager.get_next_id("customer")
        state_manager.add_customer_id(customer_id)

        rows.append(
            {
                "customer_id": customer_id,
                "first_name": fake.first_name(),
                "last_name": fake.last_name(),
                "email": fake.email(),
                "city": fake.city(),
                "state": fake.state(),
                "country": fake.country(),
                "created_at": date,
                "is_active": True,
                "record_type": "new",
            }
        )

    return pd.DataFrame(rows)


def generate_updated_customers(
    state_manager, count: int, date_input: Union[str, date]
) -> pd.DataFrame:
    """Generate updates for existing customers."""
    date = _normalize_date(date_input)
    active_customers = state_manager.get_active_customers()

    if not active_customers or count == 0:
        return pd.DataFrame()

    rows = []
    update_count = min(count, len(active_customers))
    customers_to_update = random.sample(active_customers, update_count)

    for customer_id in customers_to_update:
        rows.append(
            {
                "customer_id": customer_id,
                "first_name": fake.first_name(),
                "last_name": fake.last_name(),
                "email": fake.email(),
                "city": fake.city(),
                "state": fake.state(),
                "country": fake.country(),
                "created_at": date,
                "is_active": True,
                "record_type": "updated",
            }
        )

    return pd.DataFrame(rows)


def generate_inactive_customers(
    state_manager, count: int, date_input: Union[str, date]
) -> pd.DataFrame:
    """Mark existing customers as inactive."""
    date = _normalize_date(date_input)
    active_customers = state_manager.get_active_customers()

    if not active_customers or count == 0:
        return pd.DataFrame()

    rows = []
    inactive_count = min(count, len(active_customers))
    customers_to_deactivate = random.sample(active_customers, inactive_count)

    for customer_id in customers_to_deactivate:
        state_manager.add_inactive_customer(customer_id)
        rows.append(
            {
                "customer_id": customer_id,
                "first_name": None,
                "last_name": None,
                "email": None,
                "city": None,
                "state": None,
                "country": None,
                "created_at": date,
                "is_active": False,
                "record_type": "inactive",
            }
        )

    return pd.DataFrame(rows)


def generate_customers_for_date(
    state_manager, config: dict, date_input: Union[str, date], bad_data_injector=None
) -> pd.DataFrame:
    """Generate all customer records (new, updated, inactive) for a date.

    Args:
        state_manager: State manager instance for tracking IDs
        config: Configuration dict with 'customers' key containing 'daily' count
        date_input: Date string (YYYY-MM-DD) or date object
        bad_data_injector: Optional BadDataInjector instance

    Returns:
        DataFrame with all customer records for the date
    """
    date = _normalize_date(date_input)
    daily_config = config.get("customers", {})
    new_count = daily_config.get("daily", 100)

    # Generate different customer types
    new_df = generate_new_customers(state_manager, new_count, date)

    # 30% of new customers get updated
    updated_df = generate_updated_customers(state_manager, int(new_count * 0.3), date)

    # 5% of new customers become inactive
    inactive_df = generate_inactive_customers(
        state_manager, int(new_count * 0.05), date
    )

    # Combine all records
    df = pd.concat([new_df, updated_df, inactive_df], ignore_index=True)

    if df.empty:
        return df

    # Apply bad data injection if provided
    if bad_data_injector:
        df = bad_data_injector.apply_all(df, {"email_col": "email"})

    return df


def generate_customers(start_id, count):
    """Legacy function for backward compatibility."""
    rows = []

    for customer_id in range(start_id, start_id + count):
        rows.append(
            {
                "customer_id": customer_id,
                "first_name": fake.first_name(),
                "last_name": fake.last_name(),
                "email": fake.email(),
                "city": fake.city(),
                "state": fake.state(),
                "country": fake.country(),
                "created_at": datetime.now().strftime("%Y-%m-%d"),
            }
        )

    return pd.DataFrame(rows)
