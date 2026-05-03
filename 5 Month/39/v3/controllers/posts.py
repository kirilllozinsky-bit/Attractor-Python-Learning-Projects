from controllers import Controller
from db import DataBase
from datetime import datetime

class PostController(Controller):

    def all_posts(self):
        body = '<h1 style="color: red">This is Posts page!</h1>'
        body += '<a href="/posts">Create a new post </a>'

        for post in DataBase.all():
            body += f'<h2>Title: {post["title"]}</h2>'
            body += f'<h3>Description: {post["description"]}</h3>'
            body += f'<h2>Created at: {post["created_at"]}</h2>'
            body += '<hr>'
            body += '<br>'

        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body(body)

    def new(self):
        with open('static/post_create.html', 'r') as f:
            body = f.read()

        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body(body)

    def create(self):
        print(self.request.body)

        post = {
            'id': 5,
            'title': self.request.body.get('title')[0],
            'description': self.request.body.get('description')[0],
            'created_at': datetime.now().strftime('%m/%d/%Y')
        }

        DataBase.add(post)

        self.response.change_status(301)
        self.response.add_header('Location', '/')







