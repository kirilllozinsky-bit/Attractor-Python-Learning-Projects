from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api import views

router = DefaultRouter()
router.register(r'articles', views.ArticleViewSet, basename='article')

urlpatterns = [
        path('', include(router.urls)),
        # path('articles/<int:id>/', views.ArticleViewSet.as_view()),
        # path('comments/', views.ArticleViewSet.as_view()),
    ]
