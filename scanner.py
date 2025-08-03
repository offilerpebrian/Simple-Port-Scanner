import socket
import time

def scan_ports(target, ports):
    print(f"\nScanning {target} ...\n")
    open_ports = []

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is OPEN")
            open_ports.append(port)
        s.close()
    
    if not open_ports:
        print("No open ports found in the scanned range.")
    else:
        print(f"\nScan complete. {len(open_ports)} open ports found.")

if __name__ == "__main__":
    print("Simple Port Scanner")
    target = input("Enter target IP or domain: ")

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Invalid target address.")
        exit()

    ports_to_scan = range(1, 101)

    start_time = time.time()
    scan_ports(target_ip, ports_to_scan)
    end_time = time.time()

    print(f"\nScan finished in {round(end_time - start_time, 2)} seconds")
