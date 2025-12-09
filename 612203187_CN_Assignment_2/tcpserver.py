import socket
import threading
import webbrowser

HOST = '127.0.0.1'
PORT = 9000  # Ensure the same port is used in both client and server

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
    server_socket.listen(5)  # Allow up to 5 connections before closing
    print(f'Server started at http://{HOST}:{PORT}')
    
    for _ in range(2):  # Wait for 2 connections (client + browser)
        client_socket, addr = server_socket.accept()
        handle_client(client_socket)
    
    server_socket.close()
    print("Server and client closed.")

server_thread = threading.Thread(target=start_server)
server_thread.start()

# Open the browser automatically
webbrowser.open(f'http://{HOST}:{PORT}')

server_thread.join()
