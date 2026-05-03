from router import Router
import controllers as ctrl
import app

config = {
    'host': 'localhost',
    'port': 8000,
}

router = Router()

router.get('/', ctrl.PostController, 'all_posts')
router.get('/posts', ctrl.PostController, 'new')
router.post('/posts', ctrl.PostController, 'create')

if __name__ == '__main__':
    app.run(router, config)

