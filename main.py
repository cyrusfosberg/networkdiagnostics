import socket
import subprocess
import re

TARGET = input("Host or IP: ").strip()

print(f"\nTarget: {TARGET}")

try:
    ip = socket.gethostbyname(TARGET)
    print(f"Resolved IP: {ip}")
except socket.gaierror:
    print("DNS resolution failed.")
    exit()

try:
    result = subprocess.run(
        ["ping", "-c", "4", TARGET],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        match = re.search(
            r"min/avg/max(?:/mdev)? = ([\d.]+)/([\d.]+)/([\d.]+)",
            result.stdout
        )

        if match:
            min_latency = float(match.group(1))
            avg_latency = float(match.group(2))
            max_latency = float(match.group(3))

            print(f"Minimum: {min_latency:.2f} ms")
            print(f"Average: {avg_latency:.2f} ms")
            print(f"Maximum: {max_latency:.2f} ms")
    else:
        print("Host unreachable")
except Exception as e:
    print(f"Ping failed: {e}")

ports = [22, 80, 443]

print("\nPort Status:")

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((ip, port))

    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")

    sock.close()
