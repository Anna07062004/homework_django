from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='city_index'),
    path('news', views.news, name='city_news'),
    path('management', views.management, name='city_management'),
    path('facts', views.facts, name='city_facts'),
    path('contacts', views.contacts, name='city_contacts'),
]