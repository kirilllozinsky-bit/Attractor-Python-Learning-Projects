import socketserver
from request import Request

ADDRESS = ('localhost', 8000)

socketserver.TCPServer.allow_reuse_address = True

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        request = Request(self.rfile)
        print(request.read_line())
        print(f'Method: {request.method}')
        print(f'Uri: {request.uri}')
        print(f'Protocol: {request.protocol}')
        print(f'Headers: {request.headers}')
        print(f'Body: {request.body}')

        if request.uri == '/':
            response_body = b'<h1>Hello World!</h1>'
        else:
            response_body = b'<h1>Goodbye World!</h1>'

        response_body_len = str(len(response_body)).encode()

        response = (
                b'HTTP/1.1 500 Internal server error\r\n' +
                b'Content-Type: text/html\r\n' +
                b'Content-Length: ' + response_body_len + b'\r\n' +
                b'Connection: close\r\n' +
                b'\r\n' +
                response_body
        )

        self.wfile.write(response)

with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
    server.serve_forever()


