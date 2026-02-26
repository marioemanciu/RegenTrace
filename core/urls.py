from django.urls import path
from . import views

app_name = 'core'
urlpatterns = [
    path('request/', views.request_info, name='request_info'),
    path('references/', views.references, name='references'),
    path('treasure/<str:a>/<str:b>/<str:c>/', views.treasure, name='treasure'),
]
