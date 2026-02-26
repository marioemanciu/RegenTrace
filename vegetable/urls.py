from django.urls import path
from . import views

app_name = 'vegetable'  
urlpatterns = [
    path('', views.vegetable, name='vegetable'),  
]
