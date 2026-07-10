import socket
import threading
from encryption import encrypt, decrypt
import os

clients = {}

os.system('cls')

bind_ip = "172.16.39.8"
bind_port = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((bind_ip,bind_port))

server.listen(5)

print(f"[*] Listening on {bind_ip} at {bind_port} |")
f = open("logs.txt", "w")

def handle_client(client_socket):
    client_socket.send(encrypt("Hope you sent your name".encode()))
    name = decrypt(client.recv(1024)).decode()
    clients[name] = client_socket
    while True:
        request = client_socket.recv(1024)
        if not request:
            break
        print(f"[*] Received from {name}: {decrypt(request).decode()} |")
        message = input("Enter response: ")
        try:
            print(list(clients.keys()), "Which client to send to?")
            n = input("Enter client name: ")
            clients[n].send(encrypt(message.encode()))
        except:
            print("Invalid name |")
    
    client_socket.close()
    print(f'{name} has disconnected |')

#Multi threaded functionality
try:
    while True:

        client,addr = server.accept()
        print("[*] Accepted connection from: %s:%d" % (addr[0],addr[1]))
        f.write(addr[0] + ': ')
        f.write(str(addr[1]))
        f.write('\n--------\n')
        client_handler = threading.Thread(target=handle_client,args=(client,))
        client_handler.start()
        f.flush()

except KeyboardInterrupt:
    print("\nProgram Ended")
    f.close()
