import boto3, json

def publish_result(topic_arn: str, subject: str, message: dict, region: str = "us-east-1"):
    sns = boto3.client("sns", region_name=region)
    sns.publish(
        TopicArn=topic_arn,
        Subject=subject[:100],
        Message=json.dumps(message),
    )
