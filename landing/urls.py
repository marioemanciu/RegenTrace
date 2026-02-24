from django.urls import path
from . import views

app_name = 'landing'  # Namespacing
urlpatterns = [
    path('', views.home, name='home'),
]
