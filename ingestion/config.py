from pathlib import Path
import os

# Local generated data
LOCAL_DATA_ROOT = Path("data/raw")

# Root folder inside S3
S3_ROOT_PREFIX = "landing"

# ============================================================
# AWS Configuration
# ============================================================

AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")

AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

S3_BUCKET = os.getenv("S3_BUCKET")
