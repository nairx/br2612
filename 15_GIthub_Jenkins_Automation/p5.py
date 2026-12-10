import requests 
import os 
from dotenv import load_dotenv
load_dotenv()
JENKINS_URL=os.getenv("JENKINS_URL")
USERNAME=os.getenv("JENKINS_USER")
TOKEN=os.getenv("JENKINS_TOKEN")

job_name = "Temp-BR2612"
build_url = f"{JENKINS_URL}/job/{job_name}/build"

print(build_url)

response = requests.post(build_url,auth=(USERNAME,TOKEN))

if response.status_code in (200,201,202,302):
    print("Build Triggered Successfully")
    print(response.status_code)
else:
    print("Build Trigger Failed")
    # print(response.text)