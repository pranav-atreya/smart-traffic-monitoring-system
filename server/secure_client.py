import socket
import ssl
import time

# Self-signed cert → ignore verification
context = ssl._create_unverified_context()

server_ip = "127.0.0.1"

print("Connecting to server...")

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((server_ip, 6000))
    print("TCP connection established")

    secure_socket = context.wrap_socket(sock, server_hostname="localhost")
    print("SSL handshake done")

    message = "Hello from secure client"
    secure_socket.sendall(message.encode())
    print("Message sent")

    # 🔥 IMPORTANT: wait before closing
    time.sleep(1)

    secure_socket.close()
    print("Connection closed cleanly")

except Exception as e:
    print("Client error:", e)