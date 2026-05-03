import socketserver
from request import Request
from response import Response
from router import Router

def run(router: Router, config: dict) -> None:
    socketserver.TCPServer.allow_reuse_address = True
    ADDRESS = (config['host'], config['port'])

    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            request = Request(self.rfile)
            response = Response(self.wfile)

            if request.path_to_file:
                file = open(request.path_to_file, 'rb')
                response.set_file_body(file)
            else:
                response.add_header('Connection', 'close')
                router.run(request, response)

            response.send()

    with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
        server.serve_forever()

