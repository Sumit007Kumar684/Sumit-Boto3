import boto3
client = boto3.client('vpc')

response = client.attach_internet_gateway(
    InternetGatewayId='igw-027871396bd3797d5',
    VpcId='vpc-07829592c36243980',
)