import socket
import threading

HOST = '127.0.0.1'
PORT = 9002  # Ensure the same port is used in both client and server

def handle_client(client_socket):
    request = client_socket.recv(1024).decode('utf-8')
    print(f'Request received: {request}')
    
    http_response = """\
HTTP/1.1 200 OK

<html>
    <body>
        <h1>Hello, World!</h1>
    </body>
</html>
"""
    client_socket.sendall(http_response.encode('utf-8'))
    client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)  # Listen for 1 connection
    print(f'Server started at http://{HOST}:{PORT}')
    
    client_socket, addr = server_socket.accept()
    handle_client(client_socket)
    
    server_socket.close()
    print("Server closed.")

if __name__ == "__main__":
    server_thread = threading.Thread(target=start_server)
    server_thread.start()
    server_thread.join()
