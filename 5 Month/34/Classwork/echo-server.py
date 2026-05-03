import socket

HOST = 'localhost'
PORT = 8000

ADDRESS = (HOST, PORT)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    s.bind(ADDRESS)
    s.listen()
    print('waiting for connection')

    connection, address = s.accept()

    with connection:
        print('Connection address:', address)

        while True:
            message = connection.recv(1024)

            # if not message.strip():
            #     break
            #
            # connection.sendall(message)

            if message.decode().strip().lower() == 'end':
                break



