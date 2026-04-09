import socket
import json
import time
import random

# CHANGE THIS TO YOUR LAPTOP IP
server_ip = "172.21.49.65"
port = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

count = 0

print("Fake node started...\n")

while True:
    try:
        # simulate traffic randomly
        if random.random() < 0.5:
            count += 1

            data = {
                "node": "Intersection_2",
                "count": count
            }

            sock.sendto(json.dumps(data).encode(), (server_ip, port))
            print("Sent:", data)

        # delay between packets
        delay = random.uniform(0.5, 2)
        time.sleep(delay)

    except Exception as e:
        print("Error:", e)