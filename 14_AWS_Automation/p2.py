import boto3
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
s3 = session.client("s3")
bucket_name = 'broadridge-demo-1'
s3.create_bucket(
    Bucket = bucket_name
    CreateBucketConfiguration={
        'LocationConstraint':'ap-southeast-2'
    }
)
print("Bucket created successfully")