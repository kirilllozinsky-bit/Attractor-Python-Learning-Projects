import socket

HOST = 'localhost'
PORT = 8000

ADDRESS = (HOST, PORT)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)

s.bind(ADDRESS)
s.listen()
print('waiting for connection')

#print
connection, address = s.accept()
connection.sendall(b'Please enter your name: \n')

#input
name = connection.recv(1024)

#print Hello + name
connection.sendall(b'Hello, ' + name)

connection.close()
s.close()

