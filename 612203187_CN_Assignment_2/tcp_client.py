import socket
import webbrowser

HOST = '127.0.0.1'
PORT = 9002  # Ensure the same port is used in both client and server

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    
    # Send a request to the server
    request = "GET / HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n"
    client_socket.sendall(request.encode('utf-8'))
    
    # Receive the response from the server
    response = client_socket.recv(4096).decode('utf-8')
    print(f'Response received: {response}')
    
    # Automatically open the web page after receiving the response
    webbrowser.open(f'http://{HOST}:{PORT}')
    
    client_socket.close()

if __name__ == "__main__":
    start_client()
 