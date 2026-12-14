from django.urls import path
from secondapp.views import *
urlpatterns=[
    path("",index,name="index")
]