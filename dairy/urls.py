from django.urls import path
from . import views

app_name = 'dairy'
urlpatterns = [
    path('', views.dairy, name='dairy'),  # Matches base.html nav
]
