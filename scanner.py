import socket

# Target host or IP
target = input("Enter target IP or hostname: ")

# Ports you want to scan
ports = [21, 22, 23, 25, 53, 80, 110, 443, 8080]

print(f"Scanning {target}...\n")

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)  # 1 second timeout
    result = sock.connect_ex((target, port))
    if result == 0:
        print(f"[+] Port {port} is OPEN")
    else:
        print(f"[-] Port {port} is closed")
    sock.close()



THANK YOU...........