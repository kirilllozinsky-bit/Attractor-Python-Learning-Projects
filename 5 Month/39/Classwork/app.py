import socketserver
from request import Request
from response import Response
from router import Router

# ADDRESS = ('localhost', 8000)
#
# socketserver.TCPServer.allow_reuse_address = True
# router = Router()
#
# router.get('/', controllers.IndexController, 'index')
# router.get('/about', controllers.IndexController, 'about')
# router.get('/posts', controllers.IndexController, 'get_list')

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
                response.add_header('Content-type', 'text/html')
                router.run(request, response)

            response.send()

    with socketserver.ThreadingTCPServer(ADDRESS, Handler) as server:
        server.serve_forever()



