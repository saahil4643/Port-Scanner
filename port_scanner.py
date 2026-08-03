import socket
from concurrent.futures import ThreadPoolExecutor

target = input("Enter target IP/domain: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid target")
    exit()

start = int(input("Start Port: "))
end = int(input("End Port: "))


def scan(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)

    if s.connect_ex((target_ip, port)) == 0:
        print(f"Port {port} is OPEN")

    s.close()


print(f"\nScanning {target_ip}...\n")

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan, range(start, end + 1))

print("\nScanning Finished.")