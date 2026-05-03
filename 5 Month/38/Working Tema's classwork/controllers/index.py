from controllers import Controller

class IndexController(Controller):

    def index(self) -> None:
        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body('<h1>This is our home page</h1>')

    def about(self) -> None:
        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body('<h1>This is about us page</h1>')
