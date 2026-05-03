import socket

ADDRESS = ('localhost', 8000)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(ADDRESS)

s.listen()
print(f'Waiting for connection...')

conn, addr =  s.accept()
print(f'Conecction address: {addr}')
print(f'CON - {conn}')

conn.sendall(b'Please enter your name:  \n')

name = conn.recv(1024)

conn.sendall(b'Hello ' + name)

conn.close()

s.close()

with conn:
    print(f'Connection address: {addr}')

    while True:
        message = conn.recv(1024)

        if not message.strip():
            break

        conn.sendall(message)



