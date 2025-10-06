from django.urls import path
from .views import *

urlpatterns = [
    path('index/',index),
    path('tz/',tz),
    path('play/',play),
    path('kompaniya/',kompaniya),
    path('vaksi/',vaksi),
    path('chat/',chat),
    path('bil/',bil),
    path('cv/',cv),
    path('home/',home),
    path('user/',user)

]

