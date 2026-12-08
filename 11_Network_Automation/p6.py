import paramiko
hostname = "192.168.1.1"
username = "admin"
password = "admin"
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.RejectPolicy)
ssh.connect(hostname=hostname,username=username,password=password,timeout=10)
stdin,stdout,stderr = ssh.exec_command("hostname")
print(stdout.read().decode())
ssh.close()