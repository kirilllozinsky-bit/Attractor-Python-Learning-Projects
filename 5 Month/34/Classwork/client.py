import socket

HOST = 'localhost'
PORT = 8000

ADDRESS = (HOST, PORT)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

    s.connect(ADDRESS)

    message = s.recv(1024)
    print(f'Recieved {message.decode()}')

    s.sendall(b'John Doe')

    answer = s.recv(1024)
    print(f'Final answer: {answer.decode()}')
