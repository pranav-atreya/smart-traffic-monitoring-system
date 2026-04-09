import socket
import json

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 5005))

traffic_data = {}
congested_nodes = set()

packet_count = 0

print("Server running...\n")

while True:
    data, addr = sock.recvfrom(1024)

    packet_count += 1

    try:
        msg = json.loads(data.decode())

        node = msg.get("node", "unknown")
        count = msg.get("count", 0)

        traffic_data[node] = count

        print("Live Traffic:", traffic_data)

        for n in traffic_data:
            if traffic_data[n] > 5:
                if n not in congested_nodes:
                    print(f"🚨 CONGESTION STARTED at {n}")
                    congested_nodes.add(n)

    except:
        # Non-JSON packets (stress test)
        print(f"Packets received: {packet_count}")