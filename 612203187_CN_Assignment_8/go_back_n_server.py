import socket
import struct

def go_back_n_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to a address and port
    server_socket.bind(('localhost', 12347))

    # Listen for incoming connections
    server_socket.listen(1)

    print("Server is listening...")

    # Accept a connection
    client_socket, address = server_socket.accept()

    print("Connection from:", address)

    # Receive data from the client
    expected_packet_number = 0
    while True:
        data = client_socket.recv(1024)
        if not data:
            break

        # Extract the packet number and data
        packet_number = struct.unpack('!I', data[:4])[0]
        packet_data = data[4:]

        print("Received packet", packet_number)

        # Check if the packet is in order
        if packet_number == expected_packet_number:
            # Send an acknowledgement
            print("Sending the acknowledgement for the packet",packet_number)
            ack = struct.pack('!I', packet_number)
            client_socket.send(ack)

            # Increment the expected packet number
            expected_packet_number += 1
        else:
            # Send a negative acknowledgement
            print("Sending nack for packet",expected_packet_number-1)
            nack = struct.pack('!I', expected_packet_number - 1)
            client_socket.send(nack)

    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    go_back_n_server()