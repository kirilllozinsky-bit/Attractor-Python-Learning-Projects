"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from web import views
from api import views as api_views

urlpatterns = ([
    path('admin/', admin.site.urls),
    path('', views.show_index, name='index'),
    path('articles/<int:id>', views.article_detail_view, name='article_detail'),
    path('articles/add/', views.article_create, name='article_add'),
    path('time/', api_views.echo_view),
    path('get_token/', api_views.get_token_view),
    path('article/', api_views.article_list_view),
    path('article/<int:id>/', api_views.article_update_review),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
               + static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS))
