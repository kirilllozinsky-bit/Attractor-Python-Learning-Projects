from django.urls import path
from api import views

urlpatterns = [
    path('articles/', views.ArticleListCreateView.as_view()),
    path('articles/<int:id>/', views.ArticleReadUpdateDeleteView.as_view())

]
