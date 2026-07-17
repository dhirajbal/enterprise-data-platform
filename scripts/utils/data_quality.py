import random
import numpy as np
import pandas as pd


class BadDataInjector:
    """Centralized bad data injection for data quality testing."""
    
    def __init__(self, config: dict):
        """Initialize with bad data configuration.
        
        Config should contain:
            - nulls: float (0.0-1.0) - proportion of rows with nulls
            - duplicates: float (0.0-1.0) - proportion of duplicate rows
            - invalid_email: float (0.0-1.0) - proportion of invalid emails
        """
        self.null_rate = config.get("nulls", 0.0)
        self.duplicate_rate = config.get("duplicates", 0.0)
        self.invalid_email_rate = config.get("invalid_email", 0.0)
    
    def inject_nulls(self, df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
        """Inject random nulls into specified columns."""
        if self.null_rate == 0 or df.empty:
            return df
        
        df = df.copy()
        if columns is None:
            columns = df.columns.tolist()
        
        num_nulls = max(1, int(len(df) * self.null_rate))
        for _ in range(num_nulls):
            row_idx = random.randint(0, len(df) - 1)
            col_idx = random.randint(0, len(columns) - 1)
            df.iloc[row_idx, df.columns.get_loc(columns[col_idx])] = None
        
        return df
    
    def inject_duplicates(self, df: pd.DataFrame) -> pd.DataFrame:
        """Inject duplicate rows."""
        if self.duplicate_rate == 0 or df.empty:
            return df
        
        df = df.copy()
        num_duplicates = max(1, int(len(df) * self.duplicate_rate))
        duplicate_indices = random.choices(range(len(df)), k=num_duplicates)
        duplicate_rows = df.iloc[duplicate_indices]
        
        return pd.concat([df, duplicate_rows], ignore_index=True)
    
    def inject_invalid_emails(self, df: pd.DataFrame, email_col: str = "email") -> pd.DataFrame:
        """Inject invalid emails."""
        if self.invalid_email_rate == 0 or df.empty or email_col not in df.columns:
            return df
        
        df = df.copy()
        num_invalid = max(1, int(len(df) * self.invalid_email_rate))
        invalid_emails = [
            "invalid_email",
            "user@",
            "@domain.com",
            "user@.com",
            "user space@domain.com"
        ]
        
        for _ in range(num_invalid):
            row_idx = random.randint(0, len(df) - 1)
            df.at[row_idx, email_col] = random.choice(invalid_emails)
        
        return df
    
    def apply_all(self, df: pd.DataFrame, config: dict = None) -> pd.DataFrame:
        """Apply all bad data injection rules.
        
        Args:
            df: Input DataFrame
            config: Optional dict with 'email_col' and 'null_columns' keys
        
        Returns:
            DataFrame with injected bad data
        """
        config = config or {}
        df = self.inject_nulls(df, config.get("null_columns"))
        df = self.inject_invalid_emails(df, config.get("email_col", "email"))
        df = self.inject_duplicates(df)
        return df
