import socket
import sys

def resolve_hostname(hostname):
    try:
        # Get address info (including IP addresses) for the given hostname
        addr_info = socket.getaddrinfo(hostname, None)
        return addr_info
    except socket.gaierror:
        return None

def main():
    # Check if the correct number of arguments is provided
    # if len(sys.argv) != 2:
    #     print("Usage: python dns_resolver_getaddrinfo.py <hostname>")
    #     sys.exit(1)

    # hostname = sys.argv[1]
    hostname = input("Enter the hostname for which IP address is to be found out:-")
    addr_info = resolve_hostname(hostname)
    print(addr_info)
    if addr_info:
        print(f"IP addresses for {hostname}:")
        for info in addr_info:
            ip_address = info[4][0]
            print(ip_address)
    else:
        print(f"Could not resolve hostname: {hostname}")

if __name__ == "__main__":
    main()
