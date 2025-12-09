import socket
import time

# TCP Client (Slow Start)
def client_slow_start():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 8080))

    cwnd = 1
    threshold = 16

    while cwnd < threshold:
        print(f"Requesting {cwnd} packets")
        client_socket.sendall(str(cwnd).encode())
        response = client_socket.recv(1024).decode()
        print(response)
        cwnd *= 2  # Exponential growth (Slow Start)
        time.sleep(1)

    client_socket.close()

client_slow_start()
