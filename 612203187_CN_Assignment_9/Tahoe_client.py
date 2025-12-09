import socket
import time

# TCP Client (Tahoe)
def client_tahoe():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 8082))

    cwnd = 1
    threshold = 8

    while True:
        print(f"Requesting {cwnd} packets")
        client_socket.sendall(str(cwnd).encode())
        response = client_socket.recv(1024).decode()
        print(response)

        if cwnd < threshold:
            cwnd *= 2  # Slow Start
        else:
            cwnd += 1  # Congestion Avoidance

        # Simulate packet loss: Reset to slow start
        if cwnd >= 16:
            print("Packet loss detected! Resetting...")
            cwnd = 1
            threshold = cwnd // 2  # Adjust the threshold

        time.sleep(1)

client_tahoe()
