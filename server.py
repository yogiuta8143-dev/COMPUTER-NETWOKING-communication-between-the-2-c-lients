
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("127.0.0.1", 9999))

clients = {}

print("UDP Server Started...")

while True:
    data, address = server.recvfrom(1024)

    message = data.decode()

    if message.startswith("JOIN:"):
        name = message.split(":", 1)[1]
        clients[name] = address
        print(name, "connected")
        server.sendto(
            "Welcome to UDP Server".encode(), address
        )
        continue

    print("Message:", message)

    for name, client_address in clients.items():
        if client_address != address:
            server.sendto(
                message.encode(), client_address
            )
