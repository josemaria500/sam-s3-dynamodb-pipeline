import json
import os
import boto3

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.environ.get("TABLE_NAME")

def lambda_handler(event, context):
    print("Event received:", json.dumps(event))
    record = event["Records"][0]
    bucket = record["s3"]["bucket"]["name"]
    key = record["s3"]["object"]["key"]
    size = record["s3"]["object"].get("size", 0)

    file_id = f"{bucket}/{key}"

    # Local execution
    if os.environ.get("AWS_SAM_LOCAL"):
        print("Running locally, skipping DynamoDB write")
        return {
            "statusCode": 200,
            "body": {
                "file_id": file_id,
                "size": size,
                "status": "local"
            }
        }

    table = dynamodb.Table(TABLE_NAME)

    # Idempotency check
    response = table.get_item(Key={"file_id": file_id})
    if "Item" in response:
        print("File already processed, skipping")
        return {
            "statusCode": 200,
            "body": "Already processed"
        }

    table.put_item(
        Item={
            "file_id": file_id,
            "bucket": bucket,
            "key": key,
            "size": size
        }
    )

    return {
        "statusCode": 200,
        "body": "File processed successfully"
    }
