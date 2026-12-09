import boto3
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
s3 = session.client("s3")

s3.upload_file(
    "students.txt",
    "broadridge-demo",
    "backup/students.txt"
)

print("File uploaded successfully")