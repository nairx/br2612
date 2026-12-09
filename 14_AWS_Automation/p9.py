import boto3 
from datetime import datetime, timedelta,timezone
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
cloudwatch = session.client('cloudwatch',region_name='ap-southeast-2')
response = cloudwatch.get_metric_statistics(
    Namespace='AWS/EC2',
    MetricName='CPUUtilization',
    Dimensions=[
        {
            'Name':'InstanceId',
            'Value':'i-0545ec2d547e9f702'
        }
    ],
    StartTime = datetime.now(timezone.utc) - timedelta(hours=1),
    EndTime = datetime.now(timezone.utc),
    Period=300,
    Statistics=['Average']
)
for point in response['Datapoints']:
    print(f"{point['Average']}%")