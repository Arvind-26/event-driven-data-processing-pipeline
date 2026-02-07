import json
import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    try:
        # Get S3 details from event
        bucket_name = event['Records'][0]['s3']['bucket']['name']
        object_key = event['Records'][0]['s3']['object']['key']

        # Read uploaded file
        response = s3.get_object(Bucket=bucket_name, Key=object_key)
        file_content = response['Body'].read().decode('utf-8')

        # Simple processing: count lines
        lines = file_content.splitlines()
        record_count = len(lines)

        # Create processed result
        result = {
            "file_name": object_key,
            "total_records": record_count
        }

        # Store processed output
        processed_key = f"processed/{object_key}.json"
        s3.put_object(
            Bucket=bucket_name,
            Key=processed_key,
            Body=json.dumps(result)
        )

        return {
            "statusCode": 200,
            "body": "File processed successfully"
        }

    except Exception as e:
        print("Error processing file:", str(e))
        return {
            "statusCode": 500,
            "body": "Processing failed"
        }
