import requests 
import os 
from dotenv import load_dotenv
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
headers = {
    "Authorization":f"Bearer {GITHUB_TOKEN}",
    "Accept":"application/vnd.github+json"
}
url = "https://api.github.com/user/repos"

data = {
    "name":"python-br2612-automation1",
    "description":"Some description",
    "private":False,
    "auto_init":True
}
response = requests.post(url,headers=headers,json=data)

if response.status_code == 201:
    print("Repository Created Successfully")
    print(response.json()["html_url"])
else:
    print(response.status_code,response.text)


