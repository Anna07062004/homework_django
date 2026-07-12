from django.urls import path
from . import views

urlpatterns = [
    path('time/', views.current_datetime, name='current_datetime'),
    path('multiply/', views.multiplication_table, name='multiplication_table'),
    path('programmer/', views.programmer_day, name='programmer_day'),
]