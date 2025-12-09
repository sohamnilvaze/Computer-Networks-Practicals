import socket

#server sets up a listening socket

HOST="127.0.0.1"
# HOST=socket.gethostbyname(socket.gethostbyname())


PORT= 23456 #any nuber greater than 1023

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    print("[STARTING] Server is starting.")
    s.bind((HOST,PORT))#binds the socket wth the host
    s.listen()
    print("[LISTENING] Server is listening")
    conn , addr = s.accept() #accepting the connection.Until the connection is accepted no other  communication takes place
    #here the conn, addr is a new socket address pair where new socket named conn will interact wuth the address which is returned that is addr
    print(f"[NEW CONNECTION] { addr } connected.")
# exchanging the data between the server and client
    with conn:
        print(f"Connected by {addr}")
        while True:#this activity takes place as long as clent is sending the data
            data = conn.recv(1024).decode("utf-8")#client recieves upto 1 kilobyte of data
            print(f"Recieved  { data }")
            conn.send("Data recieved.".encode(encoding="utf-8"))
            if not data:
                # data = input("Enter the data to be sent back:-")
                # s.sendall(data.encode(encoding="utf-8"))
                break #breaks if no data is recieved from the packet
            conn.sendall(data.encode("utf-8"))
    
            conn.close()
            print(f"[DISCONNECTED] { addr } disconnected")
            break



