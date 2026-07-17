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

DEPARTMENTS = ["Sales", "IT", "HR", "Finance", "Operations", "Marketing"]


def generate_employees(state_manager, count: int, date_input: Union[str, date]) -> pd.DataFrame:
    """Generate employees (master data).
    
    Args:
        state_manager: State manager instance for tracking IDs
        count: Number of employees to generate
        date_input: Date string (YYYY-MM-DD) or date object
    
    Returns:
        DataFrame with employee records
    """
    date = _normalize_date(date_input)
    rows = []
    
    for _ in range(count):
        employee_id = state_manager.get_next_id("employee")
        
        rows.append({
            "employee_id": employee_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "phone": fake.phone_number(),
            "department": random.choice(DEPARTMENTS),
            "salary": round(random.uniform(30000, 150000), 2),
            "hire_date": date,
            "is_active": True
        })
    
    return pd.DataFrame(rows)


def generate_employees_initial(state_manager, config: dict, date_input: Union[str, date]) -> pd.DataFrame:
    """Generate initial set of employees (called once at setup).
    
    Args:
        state_manager: State manager instance
        config: Configuration dict with 'employees' key
        date_input: Date string (YYYY-MM-DD) or date object
    
    Returns:
        DataFrame with initial employee records
    """
    employee_config = config.get("employees", {})
    initial_count = employee_config.get("initial", 100)
    
    return generate_employees(state_manager, initial_count, date_input)
