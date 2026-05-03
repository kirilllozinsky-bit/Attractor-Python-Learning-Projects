class Database:
    posts = [
        {'id': 1,
         'title': 'This is first post',
         'description': 'Very good post!!!',
         'created_at': '08/26/2025'
         },
         {'id': 2,
          'title': 'This is second post',
          'description': 'Very good post!!! AGAIN!',
          'created_at': '12/31/2025'
          },
         {'id': 3,
          'title': 'This is third post',
          'description': 'Very good post!!! AGAIN! X2',
          'created_at': '01/27/2026'
          },
    ]

    @classmethod
    def all(cls):
        return cls.posts

    @classmethod
    def add(cls, post):
        cls.posts.append(post)


