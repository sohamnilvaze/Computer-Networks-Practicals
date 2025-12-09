import socket
import webbrowser

ipaddr = "127.0.0.1"
port = 1238
addr = (ipaddr, port)

def start_client():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        while True:
            req_domain = input("Enter the domain name for which the IP is needed (or type 'SHUTDOWN' to close both client and server): ")

            # Check if the user wants to shutdown the server
            if req_domain.upper() == "SHUTDOWN":
                s.sendto(req_domain.encode(), addr)
                print("Shutdown command sent. Closing client...")
                break

            # Send the domain name to the server
            s.sendto(req_domain.encode(), addr)

            # Receive the response from the server
            data, _ = s.recvfrom(1024)
            reply_id = data.decode().strip()

            print(f"The IP for the domain name {req_domain} is: {reply_id}")
            webbrowser.open(f"http://{reply_id}")

    finally:
        s.close()

if __name__ == "__main__":
    start_client()
