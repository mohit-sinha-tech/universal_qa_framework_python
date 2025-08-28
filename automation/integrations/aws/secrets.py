import boto3, json

def get_secret_value(secret_id: str, region: str = "us-east-1") -> dict:
    client = boto3.client("secretsmanager", region_name=region)
    resp = client.get_secret_value(SecretId=secret_id)
    val = resp.get("SecretString") or "{}"
    return json.loads(val)
