import socket

ADDRESS = ('localhost', 8000)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind(ADDRESS)

    s.listen()
    print(f'Waiting for connection...')

    conn, addr = s.accept()
    with conn:
        print(f'Connection address: {addr}')

        while True:
            message = conn.recv(1024)

            if not message.strip():
                break

            conn.sendall(message)

            if not message.strip():
                break

            conn.sendall(message)
