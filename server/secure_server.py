import socket
import ssl

context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("127.0.0.1", 6000))
server_socket.listen(5)

print("🔐 Secure server running on port 6000...\n")

while True:
    print("Waiting for connection...")

    client_socket, addr = server_socket.accept()
    print("Connected from:", addr)

    try:
        secure_socket = context.wrap_socket(client_socket, server_side=True)
        print("SSL handshake successful")

        while True:
            data = secure_socket.recv(1024)
            if not data:
                break
            print("Received (secure):", data.decode())

        secure_socket.close()
        print("Connection closed cleanly\n")

    except ConnectionResetError:
        print("Connection closed by client (normal)\n")

    except Exception as e:
        print("SSL Error:", e)