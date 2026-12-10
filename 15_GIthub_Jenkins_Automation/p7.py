import requests 
import os 
from dotenv import load_dotenv
load_dotenv()
JENKINS_URL=os.getenv("JENKINS_URL")
USERNAME=os.getenv("JENKINS_USER")
TOKEN=os.getenv("JENKINS_TOKEN")

job_name = "newtemp-br"

build_number = 4

console_url = (f"{JENKINS_URL}/job/{job_name}/{build_number}/consoleText")

response = requests.get(console_url,auth=(USERNAME,TOKEN))

if response.ok:
    # print(response.text)
    with open("jenkins_build.log",'w') as file:
        file.write(response.text)
else:
    print("Unable to retrieve logs")

