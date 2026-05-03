from router import Router
import controllers as ctrl
import app

config = {
    'host': 'localhost',
    'port': 8888,
}

router = Router()
#
router.get('/', ctrl.PostController, 'all_posts')#список всех постов
router.get('/posts', ctrl.PostController, 'new')#отрисовать форму
router.post('/posts', ctrl.PostController, 'create')#отрисовать данные поста

if __name__ == '__main__':
    app.run(router, config)


