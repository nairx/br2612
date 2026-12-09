import boto3 
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
ec2 = session.client('ec2',region_name='ap-southeast-2')
instance_id= "i-0545ec2d547e9f702"
ec2.start_instances(InstanceIds=[instance_id])
print(f"EC2 instance {instance_id} starting...")