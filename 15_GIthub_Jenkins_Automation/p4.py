import requests 
import os 
from dotenv import load_dotenv
load_dotenv()
JENKINS_URL=os.getenv("JENKINS_URL")
USERNAME=os.getenv("JENKINS_USER")
TOKEN=os.getenv("JENKINS_TOKEN")
response = requests.get(f"{JENKINS_URL}/api/json",auth=(USERNAME,TOKEN))
if response.status_code == 200:
    data = response.json()
    print("Jenkins Jobs")
    for job in data["jobs"]:
        print(job["name"],job["color"])

else:
    print("Connetion Failed")