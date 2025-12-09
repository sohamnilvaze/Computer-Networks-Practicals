import socket

# Define host and port
HOST = '127.0.0.1'
PORT = 9000

def start_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Connect to the server
    client_socket.connect((HOST, PORT))
    
    # Send an HTTP GET request
    request = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
    client_socket.sendall(request.encode('utf-8'))
    
    # Receive the response from the server
    response = client_socket.recv(4096).decode('utf-8')
    print(f'Response: {response}')
    
    # Close the connection
    client_socket.close()

# Start the client
start_client()
