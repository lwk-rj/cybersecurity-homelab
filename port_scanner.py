import socket
from datetime import datetime

target = "192.168.56.102"
start_port = 1
end_port = 100

print(f"Scanning {target} (ports {start_port}-{end_port})...")
print(f"Started at: {datetime.now().strftime('%H:%M:%S')}\n")

try:
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        
        result = s.connect_ex((target, port))
        if result == 0:
            try:
                banner = s.recv(1024).decode().strip()
                print(f"[+] Port {port} is OPEN | Banner: {banner}")
            except:
                print(f"[+] Port {port} is OPEN | No banner returned")
        s.close()

except KeyboardInterrupt:
    print("\nScan stopped by user.")
except socket.error as e:
    print(f"Socket error: {e}")

print("\nScan complete.")
