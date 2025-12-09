import socket
import struct
import time

def go_back_n_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the server
    client_socket.connect(('localhost', 12347))

    # Send data to the server
    packet_number = 0
    while packet_number < 10:
        #global packet
        packet_data = b"Hello, server!"

        # Pack the packet number and data
        # if(packet_number==4):
        #     packet_number+=1
        packet = struct.pack('!I', packet_number) + packet_data

        client_socket.send(packet)

        # Wait for an acknowledgement
        ack = client_socket.recv(4)
        ack_number = struct.unpack('!I', ack)[0]

        print("Received acknowledgement for packet", ack_number)

        # Check if the acknowledgement is for the current packet
        if ack_number == packet_number:
            # Increment the packet number
            packet_number += 1
        else:
            # Go back to the last acknowledged packet
            packet_number = ack_number + 1

        # Simulate a delay
        time.sleep(1)

    client_socket.close()

if __name__ == "__main__":
    go_back_n_client()