import socket

dns_table = {
    "www.google.com": "142.250.64.78",
    "www.youtube.com": "142.250.72.206",
    "www.facebook.com": "157.240.22.35",
    "www.linkedin.com": "108.174.10.10",
    "www.twitter.com": "104.244.42.1",
    "www.github.com": "140.82.121.3",
    "www.reddit.com": "151.101.1.140",
    "www.wikipedia.org": "208.80.154.224",
    "www.amazon.com": "176.32.103.205",
    "www.microsoft.com": "40.76.4.15"
}

def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 1238))
    print("Server started...")

    while True:
        data, address = s.recvfrom(1024)
        data = data.decode()

        if data == "SHUTDOWN":
            print("Shutdown command received. Closing server...")
            s.close()
            break

        print(f"{address} wants to fetch data")
        ip = dns_table.get(data, "Not Found!").encode()
        s.sendto(ip, address)

if __name__ == "__main__":
    start_server()
