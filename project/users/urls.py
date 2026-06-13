from django.urls import path
from .views import create_post, register

urlpatterns = [
    path("create-post/",create_post,name="create_post"),
    path("register/",register,name="register"),

]