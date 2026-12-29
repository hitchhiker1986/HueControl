from django.urls import path
from .views import *

app_name = 'hueControl'
urlpatterns = [
    path('bridge/', bridge, name='bridge'),
    path('discover_bridge', discover_bridge, name='discover_bridge'),
]