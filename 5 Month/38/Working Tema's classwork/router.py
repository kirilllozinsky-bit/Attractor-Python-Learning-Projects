import controllers
import exeptions
from request import Request
from response import Response


class Router:
    def __init__(self):
        self.routes = {
            'get': [],
            'post': [],
        }

    def add(
            self,
            http_method: str,
            uri: str,
            controller: controllers.Controller,
            ctrl_method: str
    ):
        self.routes[http_method.lower()].append({
            'uri': uri,
            'ctrl': controller,
            'method': ctrl_method,
        })

    def get(self, *args):
        self.add('get', *args)

    def post(self, *args):
        self.add('post', *args)

    def run(self, request: Request, response: Response) -> None:
        print(self.routes)

        http_method = request.method.lower()
        method_routes = self.routes.get(http_method)

        if not method_routes:
            return exeptions.internal_server_error(request, response)

        actual_route = None

        for route in method_routes:
            if route['uri'] != request.uri:
                continue

            actual_route = route

        if actual_route is None:
            return exeptions.not_found(request, response)

        try:
            #IndexControlle \ PostsController \ Dog
            ctrl_class = actual_route.get('ctrl')

            #Объек класса контроллер! \ dog
            ctrl = ctrl_class(request, response)

            # "get_list" -> get_list \ "index" -> idex \ "about" -> about
            ctrl_method = getattr(ctrl, actual_route['method'])
            ctrl_method()

        except Exception as e: # noqa
            return exeptions.internal_server_error(request, response)
