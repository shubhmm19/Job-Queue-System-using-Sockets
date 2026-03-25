import socket

HOST = '127.0.0.1'
PORT = 5000

job = input("Enter job: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

client.send(f"JOB {job}".encode())

response = client.recv(1024).decode()
print("Server:", response)

client.close()