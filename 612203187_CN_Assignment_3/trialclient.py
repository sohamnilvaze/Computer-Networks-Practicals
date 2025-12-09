import socket
import struct
import webbrowser

def build_dns_query(domain_name):
    # Transaction ID: A random 16-bit number
    transaction_id = 0x1a2b

    # Flags: Standard query
    flags = 0x0100
    qdcount = 1  # Number of questions
    ancount = 0  # Number of answers
    nscount = 0  # Number of authority records
    arcount = 0  # Number of additional records

    # DNS Header
    header = struct.pack('!HHHHHH', transaction_id, flags, qdcount, ancount, nscount, arcount)

    # DNS Question
    question = b''.join([struct.pack('B', len(part)) + part.encode() for part in domain_name.split('.')]) + b'\x00'
    qtype = 1  # Type A
    qclass = 1  # Class IN (Internet)

    query = header + question + struct.pack('!HH', qtype, qclass)
    return query, transaction_id

def parse_dns_flags(flags):
    # DNS Flags breakdown
    qr = (flags >> 15) & 1        # Query/Response flag
    opcode = (flags >> 11) & 0xF  # Operation code
    aa = (flags >> 10) & 1        # Authoritative Answer flag
    tc = (flags >> 9) & 1         # Truncated flag
    rd = (flags >> 8) & 1         # Recursion Desired flag
    ra = (flags >> 7) & 1         # Recursion Available flag
    z = (flags >> 4) & 0x7        # Reserved (must be zero)
    rcode = flags & 0xF           # Response code

    return qr, opcode, aa, tc, rd, ra, z, rcode

def parse_dns_response(data):
    # DNS Header unpacking
    transaction_id, flags, qdcount, ancount, _, _ = struct.unpack('!HHHHHH', data[:12])
    
    # Parse the flags
    qr, opcode, aa, tc, rd, ra, z, rcode = parse_dns_flags(flags)

    # Displaying DNS response details
    print(f"Transaction ID: {transaction_id}")
    print(f"Flags: {bin(flags)}")
    print(f"  QR (Query/Response): {qr}")
    print(f"  Opcode: {opcode}")
    print(f"  AA (Authoritative Answer): {aa}")
    print(f"  TC (Truncated): {tc}")
    print(f"  RD (Recursion Desired): {rd}")
    print(f"  RA (Recursion Available): {ra}")
    print(f"  Z (Reserved): {z}")
    print(f"  RCODE (Response Code): {rcode}")

    if ancount == 0:
        return "No answer found"

    # Parse Answer (Answer starts at byte 12 + question length)
    answer_start = 12
    while data[answer_start] != 0:
        answer_start += 1
    answer_start += 5  # Skip the terminating null byte and QTYPE/QCLASS fields

    ip_address = struct.unpack('!4B', data[answer_start:answer_start + 4])
    return '.'.join(map(str, ip_address))

def start_client():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    addr = ("127.0.0.1", 1237)

    while True:
        req_domain = input("Enter the domain name for which the IP is needed (or type 'SHUTDOWN' to close both client and server): ")
        
        # Check if the user wants to shutdown the server
        if req_domain.upper() == "SHUTDOWN":
            s.sendto(req_domain.encode(), addr)
            print("Shutdown command sent. Closing client...")
            break

        # Build and send DNS query
        query, transaction_id = build_dns_query(req_domain)
        s.sendto(query, addr)

        # Receive and parse the DNS response
        data, _ = s.recvfrom(512)
        ip_address = parse_dns_response(data)
        print(f"The IP for the domain name {req_domain} is: {ip_address}")
        
        # Open the received IP address in the web browser
        if ip_address != "No answer found":
            url = f"http://{ip_address}"
            print(f"Opening {url} in the web browser...")
            webbrowser.open(url)

    s.close()

if __name__ == "__main__":
    start_client()
