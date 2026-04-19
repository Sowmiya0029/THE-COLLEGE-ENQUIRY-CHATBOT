from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login_page'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),
    path("home/", views.index, name="index"),
    path("chat/", views.chat_api, name="chat_api"),
]
