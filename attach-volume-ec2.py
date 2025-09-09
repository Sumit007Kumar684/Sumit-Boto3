import boto3

client = boto3.client('ec2')

response = client.attach_volume(
    Device='/dev/sdb',
    InstanceId='i-0d81023fefda89390',
    VolumeId='vol-049b0d7d6649ee511',
)