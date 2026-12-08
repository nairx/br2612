import socket 
server = socket.socket() 
server.bind(("127.0.0.1",5000))
while True:
    flag = input("Connect with next client?(y/n): ")
    if flag != "y":
        break
    server.listen()
    print("Waiting for client...")
    client,address = server.accept()
    print("Client connected",address)
    while True:
        message = client.recv(1024).decode()
        if message == "bye":
            break
        print(f"Client: {message}")
        response = input("Server: ")
        client.sendall(response.encode())
    client.close()
server.close()