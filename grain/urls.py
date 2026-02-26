from django.urls import path
from . import views

app_name = 'grain'
urlpatterns = [
    path('', views.grain, name='grain'), 
]
