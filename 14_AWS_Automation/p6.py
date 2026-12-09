import boto3 
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
ec2 = session.client('ec2',region_name='ap-southeast-2')
response = ec2.describe_instances()
for reservation in response['Reservations']:
    for instance in reservation['Instances']:
        print(instance["InstanceId"])
        print(instance["State"]['Name'])
        print(instance["InstanceType"])

