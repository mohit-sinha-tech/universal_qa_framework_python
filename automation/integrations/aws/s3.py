from pathlib import Path
import boto3

def upload_dir_to_s3(local_dir: str, bucket: str, prefix: str = ""):
    s3 = boto3.client("s3")
    base = Path(local_dir)
    for path in base.rglob("*"):
        if path.is_file():
            key = str(Path(prefix) / path.relative_to(base)).replace("\\", "/")
            s3.upload_file(str(path), bucket, key)
            yield key
