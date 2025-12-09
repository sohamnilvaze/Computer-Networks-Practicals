import socket
import sys

def resolve_hostname(hostname):
    try:
        # Resolve the hostname to an IP address
        print(f"Resolving the ip address for the given hostname {hostname}")
        ip_address = socket.gethostbyname(hostname)
        return ip_address
    except socket.gaierror:
        return None

def main():
    # Check if the correct number of arguments is provided
    # if len(sys.argv) != 2:
    #     print("Usage: python dns_resolver.py <hostname>")
    #     sys.exit(1)

    # hostname = sys.argv[1]
    hostname=input("Enter the hostname for which ip address is to be found out:-")
    ip_address = resolve_hostname(hostname)

    if ip_address:
        print(f"IP address of {hostname} is {ip_address}")
    else:
        print(f"Could not resolve hostname: {hostname}")

if __name__ == "__main__":
    main()
