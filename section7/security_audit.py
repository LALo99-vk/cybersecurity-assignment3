import socket
import time

# Common ports and services
services = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS"
}

# Simple vulnerability database
vulnerabilities = {
    "FTP": "Possible anonymous login vulnerability",
    "SSH": "Check for weak credentials",
    "HTTP": "Check for XSS or SQL Injection",
    "HTTPS": "Check SSL/TLS configuration"
}


def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))
    s.close()

    return result == 0


def generate_report(target, findings):
    filename = "report.html"

    with open(filename, "w") as f:
        f.write(f"<h1>Security Audit Report for {target}</h1>")
        f.write("<table border='1'>")
        f.write("<tr><th>Port</th><th>Status</th><th>Service</th><th>Vulnerability</th></tr>")

        for port, status, service, vuln in findings:
            f.write(f"<tr><td>{port}</td><td>{status}</td><td>{service}</td><td>{vuln}</td></tr>")

        f.write("</table>")

    print(f"\nReport saved as {filename}")


target = input("Enter target IP: ")

print(f"\nScanning {target}...\n")
start = time.time()

findings = []

for port in [21, 22, 80, 443]:
    if scan_port(target, port):
        status = "OPEN"
        service = services.get(port, "Unknown")
        vuln = vulnerabilities.get(service, "None")
    else:
        status = "CLOSED"
        service = "-"
        vuln = "-"

    print(f"Port {port}: {status}")

    findings.append((port, status, service, vuln))

end = time.time()

print(f"\nScan completed in {end - start:.2f} seconds")

generate_report(target, findings)

