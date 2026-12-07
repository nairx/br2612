import ipaddress 
addressess = ["192.168.1.","10.0.0.1","256.100.1.1","google.com","10.101.0.126","142.250.0.0"]
for ip in addressess:
    try:
        address = ipaddress.ip_address(ip)
        print(ip," is a valid IP address")
        ip_address = ipaddress.ip_address(ip)
        print(ip_address.is_private)
        print(ip_address.is_global)

    except ValueError:
        print(ip," is invalid")
