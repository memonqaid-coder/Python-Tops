from django.urls import path
from newapp.views import *
urlpatterns=[
    path("",index,name="index"),
    path("about",about,name="about")
]