import socket
import time

# TCP Client (Reno)
def client_reno():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 8083))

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

        # Simulate packet loss: Enter Fast Recovery (Reno)
        if cwnd >= 16:
            print("Packet loss detected! Fast recovery...")
            cwnd = max(1, cwnd // 2)  # Fast Recovery

        time.sleep(1)

client_reno()
