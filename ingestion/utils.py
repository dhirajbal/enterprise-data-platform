import boto3
import os
from botocore.exceptions import ClientError

def get_s3_client():
    return boto3.client(
        "s3",
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_DEFAULT_REGION"),
    )


def object_exists(bucket, key):
    client = get_s3_client()

    try:
        client.head_object(Bucket=bucket, Key=key)
        return True

    except ClientError as e:
        if e.response["Error"]["Code"] == "404":
            return False

        raise
