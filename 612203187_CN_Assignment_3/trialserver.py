import socket
import struct

dns_table = {
    "www.google.com.": "142.250.64.78",
    "www.youtube.com.": "142.250.72.206",
    "www.facebook.com.": "157.240.22.35",
    "www.linkedin.com.": "108.174.10.10",
    "www.twitter.com.": "104.244.42.1",
    "www.github.com.": "140.82.121.3",
    "www.reddit.com.": "151.101.1.140",
    "www.wikipedia.org.": "208.80.154.224",
    "www.amazon.com.": "176.32.103.205",
    "www.microsoft.com.": "40.76.4.15"
}

def build_dns_response(transaction_id, domain_name):
    # DNS Header
    flags = 0x8180  # Standard query response, No error
    qdcount = 1     # Number of questions
    ancount = 1     # Number of answers
    nscount = 0     # Number of authority records
    arcount = 0     # Number of additional records

    # DNS Question
    question = b''.join([struct.pack('B', len(part)) + part.encode() for part in domain_name.split('.')]) + b'\x00'
    qtype = 1  # Type A
    qclass = 1  # Class IN (Internet)
    
    # DNS Answer
    answer_name = 0xC00C  # Pointer to the domain name in the question section
    answer_type = 1       # Type A
    answer_class = 1      # Class IN
    ttl = 300             # Time to live
    data_length = 4       # Length of the IPv4 address
    
    # Convert IP address to bytes
    ip_address = dns_table.get(domain_name, "0.0.0.0")
    ip_bytes = struct.pack('!4B', *[int(octet) for octet in ip_address.split('.')])

    # Build DNS response message
    header = struct.pack('!HHHHHH', transaction_id, flags, qdcount, ancount, nscount, arcount)
    question_section = question + struct.pack('!HH', qtype, qclass)
    answer_section = struct.pack('!HHHLH4s', answer_name, answer_type, answer_class, ttl, data_length, ip_bytes)

    return header + question_section + answer_section

def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 1237))
    print("Server started...")

    while True:
        data, address = s.recvfrom(512)
        transaction_id = struct.unpack('!H', data[:2])[0]
        domain_name = ""
        
        idx = 12
        length = data[idx]
        
        while length != 0:
            domain_name += data[idx + 1: idx + 1 + length].decode() + "."
            idx += length + 1
            length = data[idx]
        
        # Handle SHUTDOWN command
        if domain_name == "SHUTDOWN.":
            print("Shutdown command received. Closing server...")
            s.close()
            break

        # Build and send the DNS response
        response = build_dns_response(transaction_id, domain_name)
        s.sendto(response, address)

if __name__ == "__main__":
    start_server()
