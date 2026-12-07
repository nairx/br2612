import socket
server = "google.com" # "localhost"
ports = [80,443,22,3306,27017]
for port in ports:
    sock = socket.socket()
    sock.settimeout(3)
    result = sock.connect_ex((server,port))
    if result == 0:
        print(f"{port} is open")
    else:
        print(f"{port} is closed or filtered")
    sock.close()