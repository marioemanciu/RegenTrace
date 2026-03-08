from django.urls import path
from . import views

app_name = 'beef'  
urlpatterns = [
    path('trace/', views.beef_trace, name='beef_trace'), 
]