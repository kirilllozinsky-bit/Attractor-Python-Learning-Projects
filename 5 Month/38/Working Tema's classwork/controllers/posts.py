from controllers import Controller

db = [
            {'id': 1, 'title': "This is first post"},
            {'id': 2, 'title': "This is second post"},
            {'id': 3, 'title': "This is third post"},
            {'id': 4, 'title': "This is forth post"},
        ]

class PostController(Controller):

    def get_list(self):
        body = '<h1>This is Posts page!</h1>'

        for post in db:
            body += f'<h3>ID: {post["id"]} | Title: {post["title"]}</h3>'
            body += '<hr>'

        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body(body)

