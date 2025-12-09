import socket
import struct
import time

def stop_and_wait_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to the server
    client_socket.connect(('localhost', 12348))

    # Send data to the server
    for i in range(10):
        packet_number = i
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

        # Simulate a delay
        time.sleep(1)

    client_socket.close()

if __name__ == "__main__":
    stop_and_wait_client()