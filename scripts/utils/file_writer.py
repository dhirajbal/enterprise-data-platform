from pathlib import Path
from typing import Optional, Union
from datetime import date


def write_parquet(df, output_dir, filename):
    """Write DataFrame to Parquet file (backward compatible)."""
    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_parquet(
        output_dir / filename,
        index=False
    )


def write_parquet_by_date(df, base_dir: Path, date_input: Union[str, date], 
                          filename: str = "data.parquet"):
    """Write DataFrame to date-partitioned Parquet file in YYYY/MM/DD structure.
    
    Args:
        df: DataFrame to write
        base_dir: Base directory (e.g., /data/raw/customers)
        date_input: Date string (YYYY-MM-DD) or date object
        filename: Parquet filename (default: data.parquet)
    
    Example:
        # Writes to: /data/raw/customers/2025/01/15/data.parquet
        write_parquet_by_date(df, Path("/data/raw/customers"), "2025-01-15")
        # or with date object:
        write_parquet_by_date(df, Path("/data/raw/customers"), date(2025, 1, 15))
    """
    from utils.date_utils import get_date_partition_path, date_to_string
    
    # Convert date object to string if needed
    date_str = date_to_string(date_input) if not isinstance(date_input, str) else date_input
    
    date_dir = get_date_partition_path(base_dir, date_str)
    date_dir.mkdir(parents=True, exist_ok=True)
    df.to_parquet(
        date_dir / filename,
        index=False
    )