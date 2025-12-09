import socket
import struct

def stop_and_wait_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to a address and port
    server_socket.bind(('localhost', 12348))

    # Listen for incoming connections
    server_socket.listen(1)

    print("Server is listening...")

    # Accept a connection
    client_socket, address = server_socket.accept()

    print("Connection from:", address)

    # Receive data from the client
    while True:
        data = client_socket.recv(1024)
        if not data:
            break

        # Extract the packet number and data
        packet_number = struct.unpack('!I', data[:4])[0]
        packet_data = data[4:]

        print("Received packet", packet_number)
        print("Recieved data with the packet:-",packet_data)

        # Send an acknowledgement
        ack = struct.pack('!I', packet_number)
        client_socket.send(ack)

    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    stop_and_wait_server()