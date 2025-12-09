import socket
import time

# TCP Client (AIMD)
def client_aimd():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 8081))

    cwnd = 1
    threshold = 10

    while True:
        print(f"Requesting {cwnd} packets")
        client_socket.sendall(str(cwnd).encode())
        response = client_socket.recv(1024).decode()
        print(response)
        
        # AIMD logic: Increase window size additively and reset if congestion occurs
        if cwnd < threshold:
            cwnd += 1  # Additive Increase
        else:
            cwnd = max(1, cwnd // 2)  # Multiplicative Decrease

        time.sleep(1)

client_aimd()
