import boto3
client = boto3.client('vpc')
response = client.create_subnet(
    CidrBlock='10.0.1.0/24',
    VpcId='vpc-07829592c36243980',
)
response = client.create_subnet(
    CidrBlock='10.0.2.0/24',
    VpcId='vpc-07829592c36243980',
)
response = client.create_internet_gateway(
)