import socket
import struct

def selective_repeat_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to a address and port
    server_socket.bind(('localhost', 12350))

    # Listen for incoming connections
    server_socket.listen(1)

    print("Server is listening...")

    # Accept a connection
    client_socket, address = server_socket.accept()

    print("Connection from:", address)

    # Receive data from the client
    expected_packet_number = 0
    received_packets = {}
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
            if(packet_number!=4):
                ack = struct.pack('!I', packet_number)
                client_socket.send(ack)

            # Increment the expected packet number
            expected_packet_number += 1
        else:
            # Store the packet in the received packets dictionary
            received_packets[packet_number] = packet_data

            # Send a selective acknowledgement
            if(packet_number!=4):
                sack = struct.pack('!I', packet_number)
                client_socket.send(sack)
            # elif(packet_number==5):
            #     sack = struct.pack('!I', 4)
            #     client_socket.send(sack)
            #     sack = struct.pack('!I', packet_number)
            #     client_socket.send(sack)


    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    selective_repeat_server()