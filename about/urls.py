from django.urls import path
from . import views

app_name = 'RegenTrace' 
urlpatterns = [
    path('', views.about, name='about'),  
]
