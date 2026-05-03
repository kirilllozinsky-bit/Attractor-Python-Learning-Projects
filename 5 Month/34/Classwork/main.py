import socket
from datetime import datetime

HOST = 'localhost'
PORT = 8000

ADDRESS = (HOST, PORT)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)

s.bind(ADDRESS)
s.listen()
print('waiting for connection')

connection, address = s.accept()
print(f'Connection address: {address}')

now = f'Current datetime is {datetime.now()}'
connection.sendall(now.encode('utf-8'))

connection.close()
s.close()


