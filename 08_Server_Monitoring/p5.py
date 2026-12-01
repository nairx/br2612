import subprocess

servers = ["google.com","github.com","broadridge.com"]

for server in servers:
    result = subprocess.run(["ping","-n","2",server],capture_output=True,text=True)
    if result.returncode == 0:
        print(f"{server} is reachable")
    else:
        print(f"{server} is not reachable")