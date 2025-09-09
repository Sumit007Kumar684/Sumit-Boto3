import boto3
client = boto3.client('ec2')
response = client.terminate_instances(
    InstanceIds = ["i-0aa85752cfd29c152"]
)