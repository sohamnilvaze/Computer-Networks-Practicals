import socket

#client initiates the connection

data=input("Enter the data to be sent to the server.\n")

HOST="127.0.0.1"
# HOST=socket.gethostbyname(socket.gethostbyname())
PORT=23456

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.connect((HOST,PORT))#Connecting to the desired host and port of server

#exchange of the data
    s.send(data.encode(encoding="utf-8"))#preceeding b denoted that data is sent in form of 8 bit units
    msg=s.recv(1024).decode("utf-8")
    print(f"Message Recieved is { msg }")


    



