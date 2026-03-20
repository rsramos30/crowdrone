from __future__ import annotations

import hashlib
from io import BytesIO

import boto3
from fastapi import UploadFile

from src.core.storage.base import StorageAdapter, StoredObject


class S3StorageAdapter(StorageAdapter):
    def __init__(
        self,
        bucket: str,
        endpoint_url: str | None,
        access_key_id: str | None,
        secret_access_key: str | None,
    ) -> None:
        self.bucket = bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=endpoint_url,
            aws_access_key_id=access_key_id,
            aws_secret_access_key=secret_access_key,
        )

    def ensure_ready(self) -> None:
        existing = {bucket["Name"] for bucket in self.client.list_buckets().get("Buckets", [])}
        if self.bucket not in existing:
            self.client.create_bucket(Bucket=self.bucket)

    def save_upload(self, destination_key: str, upload: UploadFile) -> StoredObject:
        upload.file.seek(0)
        content = upload.file.read()
        self.client.upload_fileobj(Fileobj=BytesIO(content), Bucket=self.bucket, Key=destination_key)
        checksum = hashlib.sha256(content).hexdigest()
        return StoredObject(
            uri=f"s3://{self.bucket}/{destination_key}",
            checksum=checksum,
            size_bytes=len(content),
        )

