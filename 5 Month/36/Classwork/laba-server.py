import random
import socketserver
from request import Request

ADDRESS = ('localhost', 8000)

socketserver.TCPServer.allow_reuse_address = True

SECRET_NUMBERS = [6, 1, 9, 7]

class Handler(socketserver.StreamRequestHandler):

    def get(self) -> str:
        return (
            '<p>Guess 4 numbers.Enter them separated with spaces:</p>'
            '<form method="POST" action="/">'
            '<input type="text" name="numbers"/>'
            '<input type="submit" value="Send"/>'
            '</form >'
        )

    def post(self, request):
        print(request.body)

        numbers = request.body['numbers']

        split_numbers = numbers[0].split()

        numbers = [int(i) for i in split_numbers]
        print(SECRET_NUMBERS)

        return (
            '<p>Guess 4 numbers.Enter them separated with spaces:</p>'
            '<form method="POST" action="/">'
            '<input type="text" name="numbers"/>'
            '<input type="submit" value="Send"/>'
            '</form >'
            f'<p>Cows: Bulls: </p>'
        )

    def handle(self):
        request = Request(self.rfile)

        if request.method == 'GET':
            response_body = self.get()
        elif request.method == 'POST':
            response_body = self.post(request)
        else:
            response_body = '<h1>Wrong method</h1>'

        response_body_len = str(len(response_body)).encode()

        response = (
            'HTTP/1.1 200 OK',
            'Content-Type: text/html',
            f'Content-Length: {response_body_len}'
            f'Connection: close',
            '',
            response_body
        )

        response_as_bytes = '\r\n'.join(response).encode()

        self.wfile.write(response_as_bytes)



with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
    server.serve_forever()


