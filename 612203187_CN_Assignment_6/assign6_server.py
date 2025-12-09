import socket
import threading
from datetime import datetime

# Global list to hold all connected clients
clients = []
nicknames = []
server_running = True

def broadcast(message, _client=None):
    # Send message to all clients except the sender (optional)
    for client in clients:
        if client != _client:
            try:
                client.send(message)
            except:
                # In case a client is already closed
                client.close()
                clients.remove(client)

def handle_client(client):
    while True:
        try:
            # Receiving message from client
            message = client.recv(1024)
            if not message:
                break
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            broadcast(f"[{current_time}] {message.decode()}".encode(), client)
        except:
            break

    # If client connection is broken, remove it and notify others
    if client in clients:
        index = clients.index(client)
        nickname = nicknames[index]
        broadcast(f"{nickname} has left the chat.".encode(), client)
        clients.remove(client)
        nicknames.remove(nickname)
    client.close()

def receive():
    global server_running
    while server_running:
        try:
            client, address = server.accept()
            print(f"Connected with {str(address)}")

            client.send("NICK".encode())
            nickname = client.recv(1024).decode()
            nicknames.append(nickname)
            clients.append(client)

            print(f"Nickname of the client is {nickname}")
            broadcast(f"{nickname} has joined the chat.".encode())
            client.send(f"Connected to the server as {nickname}".encode())

            thread = threading.Thread(target=handle_client, args=(client,))
            thread.start()
        except:
            break

def stop_server():
    global server_running
    while True:
        cmd = input("Enter 'stop' to shut down the server: \n").strip().lower()
        if cmd == 'stop':
            server_running = False
            # Inform all clients about the server shutdown
            broadcast("Server is shutting down.".encode())
            for client in clients:
                client.close()
            server.close()
            print("Server shut down.")
            break

# Server setup
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5555))
server.listen()

print("Server is listening...")

# Starting the server threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

# Command to stop the server
stop_thread = threading.Thread(target=stop_server)
stop_thread.start()

# Ensuring the program exits when server is stopped
receive_thread.join()
stop_thread.join()
