import socket

# TCP Server (Slow Start)
def server_slow_start():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 8080))
    server_socket.listen(1)
    print("Server is listening on port 8080...")

    conn, addr = server_socket.accept()
    print(f"Connected to {addr}")

    while True:
        data = conn.recv(1024).decode()
        if not data:
            break
        print(f"Received request for {data} packets")
        conn.sendall(f"Sent {data} packets successfully.".encode())
    
    conn.close()
    server_socket.close()

server_slow_start()
