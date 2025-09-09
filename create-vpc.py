import boto3
client = boto3.client('vpc')
response = client.create_vpc(
    CidrBlock='10.0.0.0/16',
)