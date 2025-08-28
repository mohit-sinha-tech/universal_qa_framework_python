import boto3, time

def put_test_run_record(table_name: str, run_id: str, status: str, meta: dict, region: str = "us-east-1"):
    db = boto3.resource("dynamodb", region_name=region)
    table = db.Table(table_name)
    item = {"run_id": run_id, "ts": int(time.time()), "status": status, "meta": meta}
    table.put_item(Item=item)
    return item
