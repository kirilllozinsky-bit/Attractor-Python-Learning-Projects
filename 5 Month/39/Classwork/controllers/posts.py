from controllers import Controller
from database import Database
from datetime import datetime

class PostController(Controller):
    def all_posts(self):
        body = '<h1 style="color: red">This is Posts Page</h1>'

        for post in Database.all():
            body += f'<h2>Title: {post["title"]}</h2>'
            body += f'<h3>Description: {post["description"]}</h3>'
            body += f'<h4>Created at: {post["created_at"]}</h4>'
            body += '<hr>'
            body += '<br>>'


        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body(body)


