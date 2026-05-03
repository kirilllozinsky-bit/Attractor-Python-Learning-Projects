from request import Request
from response import Response

def not_found(request: Request, response: Response):
    response.change_status(404)
    response.add_header('Content-Type', 'text/html')
    response.set_body("<h1>Nothing was found!</h1>")

def internal_server_error(request: Request, response: Response):
    response.change_status(500)
    response.add_header('Content-Type', 'text/html')
    response.set_body("<h1>Oh no.... something went wrong!!</h1>")
