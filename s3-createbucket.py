import boto3

client = boto3.client('s3')

response = client.create_bucket(
    Bucket='boto3-sumit-9th-september-2025',
    CreateBucketConfiguration={
        'LocationConstraint': 'ap-south-1',
    },
)

print(response)