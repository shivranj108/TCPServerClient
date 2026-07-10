import socket
from encryption import encrypt, decrypt

import os

os.system("cls")

target_host = "172.16.39.8"
target_port = 9999

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((target_host,target_port))
print("Connected to server |")
print("Enter your name first |")
while True:
    message = input("Enter message: ")
    if message.lower() == "quit":
        break

    client.send(encrypt(message.encode()))
    response = client.recv(4096)
    print('=> ', decrypt(response).decode(), ' |')

