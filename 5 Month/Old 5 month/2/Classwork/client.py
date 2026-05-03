import socket

ADDRESS = ('localhost', 8000)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(ADDRESS)

    message = s.recv(1024)

    print(f'Recieved message: {message}')

    s.sendall(b'John Doe')

    answer = s.recv(1024)
    print(f'Recieved answer: {answer.decode()}')