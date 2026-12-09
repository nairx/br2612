import boto3
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")

s3 = session.client("s3")
response = s3.list_buckets() 
for bucket in response["Buckets"]:
    print(bucket["Name"])