from controllers import Controller

class PostController(Controller):
    def get_list(self):
        database = [
            {'id': 1, 'title': 'This is first post'},
            {'id': 2, 'title': 'This is first post'},
            {'id': 3, 'title': 'This is first post'},
            {'id': 4, 'title': 'This is first post'}
        ]

        body = '<h1>This is Posts Page</h1>'

        for post in database:
            body += f'<h3>ID: {post["id"]} | Title: {post["title"]}</h3>'
            body += '<hr>'

        self.response.add_header('Content-Type', 'text/html')
        self.response.set_body(body)


