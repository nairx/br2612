from netmiko import ConnectHandler
device = {
    "device_type":"cisco_iOS",
    "host":"192.168.0.1",
    "username":"admin",
    "password":"password",
    "secret":"enable_password"
}
connection = ConnectHandler(**device)
connection.enable()
output = connection.send_command("show ip interface brief")
print(output)
connection.disconnect()