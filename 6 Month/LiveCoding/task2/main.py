from router import Router
import controllers as ctrl
import app

config = {
    'host': 'localhost',
    'port': 7777,
}

router = Router()

router.get('/', ctrl.AnimalsController, 'index_show')
router.get('/cat', ctrl.AnimalsController, 'show_cat')
router.get('/dog', ctrl.AnimalsController, 'show_dog')
router.get('/crocodile', ctrl.AnimalsController, 'show_crocodile')

if __name__ == '__main__':
    app.run(router, config)
