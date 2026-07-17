from django.urls import path
from . import views

urlpatterns = [
    path('', views.song, name='song_default'),
    path('fr', views.song_fr, name='song_fr'),
    path('de', views.song_de, name='song_de'),
    path('es', views.song_es, name='song_es'),
    path('toyota', views.toyota, name='toyota'),
    path('honda', views.honda, name='honda'),
    path('renault', views.renault, name='renault'),
    path('weekday', views.weekday, name='weekday'),
    path('headphones', views.headphones, name='headphones'),
]