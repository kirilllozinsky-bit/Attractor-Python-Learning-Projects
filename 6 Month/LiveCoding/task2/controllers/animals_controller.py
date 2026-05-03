from email.quoprimime import body_check
from controllers import Controller

class AnimalsController(Controller):
    def show_cat(self):
        body = '<h1>Hello world</h1>'
        body += '<img src="cat.jpg">'
        self.response.set_body(body)
        self.response.add_header('Content-Type', 'text/html')

    def show_dog(self):
        body = '<h1>Hello world</h1>'
        body += '<img src="dog.jpg">'
        self.response.set_body(body)
        self.response.add_header('Content-Type', 'text/html')

    def show_crocodile(self):
        body = '<h1>Hello world</h1>'
        body += '<img src="crocodile.jpg">'
        self.response.set_body(body)
        self.response.add_header('Content-Type', 'text/html')

    def index_show(self):
        body = '<h1>Hello world</h1><br>'

        body += '<a href="/cat">cat</a><br>'
        body += '<a href="/dog">dog</a><br>'
        body += '<a href="/crocodile">crocodile</a>'
        self.response.set_body(body)
        self.response.add_header('Content-Type', 'text/html')


