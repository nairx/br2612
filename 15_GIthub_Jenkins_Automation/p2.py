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

response = requests.get(url,headers=headers)

if response.status_code == 200:
    repos = response.json()
    for repo in repos:
        print(repo["name"])
else:
    print(response.text)

