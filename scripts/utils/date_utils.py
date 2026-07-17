from datetime import datetime, timedelta, date
from pathlib import Path
from typing import List, Tuple, Union


def parse_date(date_input: Union[str, date]) -> datetime:
    """Parse date string or date object in YYYY-MM-DD format.
    
    Args:
        date_input: Date string (YYYY-MM-DD) or datetime.date object
    
    Returns:
        datetime object
    """
    if isinstance(date_input, datetime):
        return date_input
    elif isinstance(date_input, date):
        # Convert date object to datetime
        return datetime.combine(date_input, datetime.min.time())
    elif isinstance(date_input, str):
        return datetime.strptime(date_input, "%Y-%m-%d")
    else:
        raise TypeError(f"Expected str or date, got {type(date_input)}")


def date_to_string(date_obj: Union[datetime, date, str]) -> str:
    """Convert datetime or date to YYYY-MM-DD string format."""
    if isinstance(date_obj, str):
        return date_obj
    elif isinstance(date_obj, datetime):
        return date_obj.strftime("%Y-%m-%d")
    elif isinstance(date_obj, date):
        return date_obj.strftime("%Y-%m-%d")
    else:
        raise TypeError(f"Expected str, datetime, or date, got {type(date_obj)}")


def date_range(start_date: Union[str, date], days: int) -> List[str]:
    """Generate list of date strings for a given date range.
    
    Args:
        start_date: Start date as string (YYYY-MM-DD) or date object
        days: Number of days to generate
    
    Returns:
        List of date strings in YYYY-MM-DD format
    """
    start = parse_date(start_date)
    return [date_to_string(start + timedelta(days=i)) for i in range(days)]


def get_date_partition_path(base_path: Path, date: Union[str, date]) -> Path:
    """Get partitioned path for a date in YYYY/MM/DD structure.
    
    Args:
        base_path: Base directory (e.g., /data/raw/customers)
        date: Date string (YYYY-MM-DD) or date object
    
    Returns:
        Path with year/month/date structure (e.g., /data/raw/customers/2025/01/01/)
    """
    parsed_date = parse_date(date)
    year = parsed_date.strftime("%Y")
    month = parsed_date.strftime("%m")
    day = parsed_date.strftime("%d")
    return base_path / year / month / day


def date_path_exists(base_path: Path, date: Union[str, date]) -> bool:
    """Check if a partition path exists for a given date."""
    return get_date_partition_path(base_path, date).exists()


def create_date_partition(base_path: Path, date: Union[str, date]) -> Path:
    """Create date partition directory in YYYY/MM/DD structure."""
    date_path = get_date_partition_path(base_path, date)
    date_path.mkdir(parents=True, exist_ok=True)
    return date_path


def get_last_n_dates(end_date: Union[str, date], n: int) -> List[str]:
    """Get the last N dates including end_date."""
    end = parse_date(end_date)
    return [date_to_string(end - timedelta(days=i)) for i in range(n - 1, -1, -1)]


def date_to_partition_path_string(date_input: Union[str, date]) -> str:
    """Convert date to partition path string (YYYY/MM/DD).
    
    Args:
        date_input: Date string (YYYY-MM-DD) or date object
    
    Returns:
        Partition path string (e.g., 2025/01/15)
    """
    parsed_date = parse_date(date_input)
    return f"{parsed_date.year:04d}/{parsed_date.month:02d}/{parsed_date.day:02d}"
