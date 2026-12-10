import requests 
import os 
from dotenv import load_dotenv
load_dotenv()
JENKINS_URL=os.getenv("JENKINS_URL")
USERNAME=os.getenv("JENKINS_USER")
TOKEN=os.getenv("JENKINS_TOKEN")

job_name = "newtemp-br"
api_url = f"{JENKINS_URL}/job/{job_name}/lastBuild/api/json"

response = requests.get(api_url,auth=(USERNAME,TOKEN))

build = response.json()

print(build['number'])
print(build['result'])

