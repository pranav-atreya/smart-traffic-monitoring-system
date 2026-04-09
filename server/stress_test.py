import socket
import time

server_ip = "172.21.49.65"
port = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Starting stress test...\n")

packets_sent = 5000

start_time = time.time()

for i in range(packets_sent):
    message = str(i)
    sock.sendto(message.encode(), (server_ip, port))

end_time = time.time()

print(f"Sent {packets_sent} packets in {end_time - start_time:.2f} seconds")