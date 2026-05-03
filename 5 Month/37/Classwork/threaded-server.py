import socketserver
from request import Request
from response import Response

ADDRESS = ('localhost', 8000)

socketserver.TCPServer.allow_reuse_address = True

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        request = Request(self.rfile)
        response =  Response(self.wfile)

        if request.path_to_file:
            file = open(request.path_to_file, 'rb')
            response.set_file_body(file)
        else:
            response.add_header('Content-type', 'text/html')
            response.add_header('Connection', 'close')
            response_body = '<h1>Hello World</h1>'
            response.set_body(response_body)

        response.send()

with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
    server.serve_forever()


