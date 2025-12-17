# SAM S3 to DynamoDB Pipeline

This project demonstrates a simple AWS Serverless Application Model (SAM) pipeline where files uploaded to an S3 bucket trigger a Lambda function that stores metadata in DynamoDB.

## Architecture

- **S3 Bucket (`sam-app-input`)**  
  Stores uploaded files. Each new object creation event triggers the Lambda.

- **Lambda Function (`FileProcessorFunction`)**  
  Processes the S3 event, extracts file information (bucket name, object key, size), and writes metadata into DynamoDB.

- **DynamoDB Table (`sam-app-metadata`)**  
  Stores metadata records for each uploaded file.

## Template Overview

The `template.yaml` defines:

- An S3 bucket for file uploads.
- A DynamoDB table with a primary key `file_id`.
- A Lambda function with:
  - An environment variable pointing to the DynamoDB table.
  - Policies for DynamoDB CRUD access and generic S3 read access.
  - An S3 event trigger for `ObjectCreated` events.

## Deployment & Usage

Build and deploy:
```bash
sam build
sam deploy
```

Deploy the stack:
```bash
sam deploy
```

⚠️ Make sure you have created a deployment bucket beforehand, for example:  
`sam-deploy-bucket-jose123`

Usage – upload a file to the S3 bucket:
```bash
aws s3 cp ./test.txt s3://sam-app-input/
```

Usage – view Lambda logs:
```bash
sam logs --stack-name sam-app --region eu-west-1 --name FileProcessorFunction
```

Usage – verify data in DynamoDB:
```bash
aws dynamodb scan --table-name sam-app-metadata
```

## Local Testing

Sample event (`s3_event.json`):
```json
{
  "Records": [
    {
      "s3": {
        "bucket": {
          "name": "test-input-bucket"
        },
        "object": {
          "key": "example.csv",
          "size": 4567
        }
      }
    }
  ]
}
```

Run the Lambda locally:
```bash
sam local invoke FileProcessorFunction -e event.json
```

## Requirements

- AWS CLI configured with credentials
- AWS SAM CLI
- Python 3.12
- An S3 deployment bucket created in your AWS account
