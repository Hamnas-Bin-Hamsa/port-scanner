import socket

def scan_ports(target, ports):
    print(f"\n[+] Scanning target: {target}")
    print("[+] Scanning ports...\n")

    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)

            result = sock.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN] Port {port}")

            sock.close()

        except KeyboardInterrupt:
            print("\n[!] Exiting...")
            exit()

        except socket.gaierror:
            print("[!] Hostname could not be resolved")
            exit()

        except socket.error:
            print("[!] Couldn't connect to server")
            exit()


if __name__ == "__main__":
    target = input("Enter target IP or domain: ")

    # Common ports
    ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3389]

    scan_ports(target, ports)