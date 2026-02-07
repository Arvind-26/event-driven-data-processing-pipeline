import json
import boto3
from datetime import datetime

s3 = boto3.client('s3')

BUCKET_NAME = None  # Will be auto-detected

def lambda_handler(event, context):
    global BUCKET_NAME

    try:
        # Discover bucket name from environment (first invocation)
        if not BUCKET_NAME:
            BUCKET_NAME = context.invoked_function_arn.split(":")[4]

        # List processed files
        response = s3.list_objects_v2(
            Bucket=BUCKET_NAME,
            Prefix="processed/"
        )

        total_files = 0
        total_records = 0

        for item in response.get('Contents', []):
            obj = s3.get_object(Bucket=BUCKET_NAME, Key=item['Key'])
            data = json.loads(obj['Body'].read().decode('utf-8'))

            total_files += 1
            total_records += data.get("total_records", 0)

        # Create daily report
        report = {
            "date": datetime.utcnow().strftime("%Y-%m-%d"),
            "files_processed": total_files,
            "total_records": total_records
        }

        report_key = f"reports/daily-report-{report['date']}.json"

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=report_key,
            Body=json.dumps(report, indent=2)
        )

        return {
            "statusCode": 200,
            "body": "Daily report generated successfully"
        }

    except Exception as e:
        print("Error generating report:", str(e))
        return {
            "statusCode": 500,
            "body": "Report generation failed"
        }
