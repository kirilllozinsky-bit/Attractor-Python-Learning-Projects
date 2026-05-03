from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api import views

router = DefaultRouter()
router.register('articles', views.ArticleViewSet)
urlpatterns = [
        path('', include(router.urls)),
        # path('articles/', views.ArticleListCreateView.as_view()),
        path('articles/<int:id>/', views.ArticleReadUpdateDeleteView.as_view()),
        # path('comments/', views.CommentListCreateView.as_view()),
    ]
