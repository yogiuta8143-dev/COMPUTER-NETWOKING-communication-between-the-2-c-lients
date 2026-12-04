
import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server = ("127.0.0.1", 9999)

name = "Client1"

client.sendto(("JOIN:" + name).encode(), server)

def receive():
    while True:
        try:
            data, address = client.recvfrom(1024)
            print("\nReceived:", data.decode())
        except OSError:
            break

threading.Thread(target=receive, daemon=True).start()

while True:
    msg = input("Client1: ")

    if msg.lower() == "exit":
        break

    client.sendto((name + ": " + msg).encode(), server)

client.close()
