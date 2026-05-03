import socketserver
from request import Request

ADDRESS = ('localhost', 8000)

socketserver.TCPServer.allow_reuse_address = True

# class Handler(socketserver.StreamRequestHandler):
#     def handle(self):
#         self.request.sendall(b'Please Enter your name: \n')
#
#         name = self.request.recv(1024)
#
#         self.request.sendall(b'Hello ' + name)
#
# with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
#     server.serve_forever()

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        request = Request(self.rfile)
        # print(f'Request line: {request.request_line}')
        print(f'Method: {request.method}')
        print(f'URI: {request.uri}')
        print(f'Method: {request.protocol}')
        print(f'Headers: {request.headers}')

        response_body = b'<h1>Hello World/<h1>'
        response_body_len = str(len(response_body)).encode()

        response = (
                    b'HTTP/1.1 200 OK\r\n' +
                    b'Content-Type: text/html\r\n' +
                    b'Content-Length: ' + response_body_len + b'\r\n' +
                    b'Connection: close\r\n' +
                    response_body
                    )

        self.wfile.write(response )

        # if request.uri == 'Registration':
        #     '1111'
        # elif request.uri == 'Login':
        #     '2222'
        # elif request.uri == 'Logout':
        #     '3333'


with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
    server.serve_forever()