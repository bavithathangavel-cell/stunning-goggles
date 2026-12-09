
import socket

def check_port(host, port):
    try:
        ip_address = socket.gethostbyname(host)

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((ip_address, port))

        if result == 0:
            print(f"Port {port}: Open")
        else:
            print(f"Port {port}: Closed")

        sock.close()

    except socket.gaierror:
        print("Error: Host name could not be resolved.")

    except OSError as e:
        print(f"Connection error: {e}")


print("===== PORT STATUS CHECKER =====")

host = input("Enter host (127.0.0.1 or scanme.nmap.org): ").strip()

allowed_hosts = ["127.0.0.1", "localhost", "scanme.nmap.org"]

if host not in allowed_hosts:
    print("Error: Only localhost or scanme.nmap.org is allowed.")

else:
    try:
        port_input = input("Enter port or range (example: 8000 or 20-25): ")

        if "-" in port_input:
            start, end = map(int, port_input.split("-"))

            if start < 1 or end > 65535 or start > end:
                print("Invalid port range.")

            elif end - start + 1 > 100:
                print("Maximum 100 ports allowed.")

            else:
                for port in range(start, end + 1):
                    check_port(host, port)

        else:
            port = int(port_input)

            if port < 1 or port > 65535:
                print("Invalid port number.")
            else:
                check_port(host, port)

    except ValueError:
        print("Please enter a valid port number or range.")
