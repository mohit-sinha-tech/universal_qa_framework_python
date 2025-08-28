import boto3

def get_param(name: str, region: str = "us-east-1", with_decryption: bool = False) -> str | None:
    ssm = boto3.client("ssm", region_name=region)
    try:
        return ssm.get_parameter(Name=name, WithDecryption=with_decryption)["Parameter"]["Value"]
    except ssm.exceptions.ParameterNotFound:
        return None
