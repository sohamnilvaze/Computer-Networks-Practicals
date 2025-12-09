import socket
import threading
from datetime import datetime
import sys

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print(message)
        except:
            print("An error occurred! Connection closed.")
            client.close()
            sys.exit()

def write():
    while True:
        message = input()
        if message.lower() == 'exit':
            client.send(f"{nickname} has left the chat.".encode())
            client.close()
            print("You have left the chat.")
            sys.exit()
        else:
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            client.send(f"[{current_time}] {nickname}: {message}".encode())

# Connect to the server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5555))

nickname = input("Enter your nickname: ")
client.send(nickname.encode())

# Starting the client threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()

# Ensure program exits when client connection closes
receive_thread.join()
write_thread.join()
