from django.urls import path
from . import views

app_name = 'requestinfo'

urlpatterns = [
    path('', views.request_info, name='request_info'),
]
