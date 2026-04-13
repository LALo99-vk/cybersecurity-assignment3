import socket
import time

def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))
    s.close()

    return result == 0


target = input("Enter target IP: ")
ports = input("Enter ports (comma-separated): ").split(",")

start_time = time.time()
results = []

print(f"\nScanning {target}...\n")

for port in ports:
    port = int(port.strip())

    if scan_port(target, port):
        output = f"Port {port}: OPEN"
    else:
        output = f"Port {port}: CLOSED"

    print(output)
    results.append(output + "\n")

end_time = time.time()

# Save results
with open("scan_results.txt", "w") as f:
    f.writelines(results)

print(f"\nScan completed in {end_time - start_time:.2f} seconds")
