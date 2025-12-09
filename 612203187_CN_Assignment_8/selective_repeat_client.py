import socket
import struct
import time

def selective_repeat_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the server
    client_socket.connect(('localhost', 12350))

    # Send data to the server
    packet_number = 0
    sent_packets = {}
    while packet_number < 10:
        packet_data = b"Hello, server!"

        # Pack the packet number and data
        packet = struct.pack('!I', packet_number) + packet_data

        client_socket.send(packet)

        # Store the packet in the sent packets dictionary
        sent_packets[packet_number] = packet_data

        # Wait for an acknowledgement
        ack = client_socket.recv(4)
        ack_number = struct.unpack('!I', ack)[0]

        print("Received acknowledgement for packet", ack_number)

        # Check if the acknowledgement is for the current packet
        if ack_number == packet_number:
            # Increment the packet number
            packet_number += 1
        else:
            # Retransmit the lost or corrupted packet
            packet = struct.pack('!I', ack_number) + sent_packets[ack_number]
            client_socket.send(packet)

        # Simulate a delay
        time.sleep(1)

    client_socket.close()

if __name__ == "__main__":
    selective_repeat_client()