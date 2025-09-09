import boto3

client = boto3.client('iam')

response = client.attach_user_policy(
    UserName='SumitKumarSingh',
    PolicyArn='arn:aws:iam::aws:policy/AmazonEC2FullAccess',
)
response = client.attach_user_policy(
    UserName='SumitKumarSingh',
    PolicyArn='arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess',
)