import boto3 
from datetime import datetime, timedelta,timezone
session = boto3.Session(profile_name="boto3-lab",region_name="ap-southeast-2")
ce = session.client("ce",region_name="ap-southeast-2")
response = ce.get_cost_and_usage(
    TimePeriod={"Start":"2026-11-09","End":"2026-12-09"},
    Granularity="MONTHLY",
    Metrics=["UnblendedCost"],
    GroupBy=[{"Type":"DIMENSION","Key":"SERVICE"}]
)
for result in response["ResultsByTime"]:
    for group in result["Groups"]:
        print(
            group["Keys"][0],group["Metrics"]["UnblendedCost"]["Amount"]
        )