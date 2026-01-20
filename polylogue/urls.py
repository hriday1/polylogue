"""
URL configuration for polylogue project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from core import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/', views.starter_course, name='starter-course'),
    path('course/next/', views.course_next, name='course-next'),
    path('course/back/', views.course_back, name='course-back'),
    path('book/', views.starter_book, name='starter-book'),
    path('book/next/', views.book_next, name='book-next'),
    path('book/back/', views.book_back, name='book-back'),
    path('admin/', admin.site.urls),
]
