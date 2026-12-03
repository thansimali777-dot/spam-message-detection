"""
URL configuration for spammsgdetection project.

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

from myapp import views

urlpatterns = [
    path('login_page/',views.login_page),
    path('login_post/',views.login_post),
    path('admin_home/',views.admin_home),
    path('user_home/',views.user_home),
    path('user_register/',views.user_register),
    path('user_register_post/',views.user_register_post),
    path('spam_msg/',views.spam_msg),
    path('spam_msg_post/',views.spam_msg_post),
    path('view_result/',views.view_result),
    path('view_users/',views.view_users),
    path('admin_view_results/',views.admin_view_results),
]
