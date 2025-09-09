import boto3
s3 = boto3.client('s3')
with open('sumit.txt','rb') as data:
    s3.upload_fileobj(data, 'boto3-sumit-9th-september-2025', 'sumit.txt')