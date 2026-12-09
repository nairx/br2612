# import boto3
# session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
# s3 = session.client("s3")
# s3.delete_object(
#     Bucket = "broadridge-demo",
#     Key='backup/students.txt'
# )
# print("Object deleted")


# import boto3
# session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
# s3 = session.client("s3")
# s3.delete_object(
#     Bucket = "broadridge-demo",
#     Key='backup'
# )
# print("Object deleted")


import boto3
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
s3 = session.client("s3")
s3.delete_bucket(
    Bucket = "broadridge-demo"
)
print("Bucket deleted")