import boto3 
iam_group = boto3.client('iam')
response = iam_group.create_group(
    GroupName = 'aws-boto3-project'
)