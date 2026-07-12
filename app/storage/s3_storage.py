import boto3
import os
from app.config.settings import (
    AWS_ACCESS_KEY_ID,
    AWS_SECRET_ACCESS_KEY,
    AWS_REGION,
    S3_BUCKET,
)


class S3Storage:

    def __init__(self):
        self.client = boto3.client(
            "s3",
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            region_name=AWS_REGION,
        )

    def upload_file(self, file_path):

        filename = os.path.basename(file_path)

        self.client.upload_file(
            file_path,
            S3_BUCKET,
            filename
        )

        print(f"✅ Uploaded {filename} to S3")