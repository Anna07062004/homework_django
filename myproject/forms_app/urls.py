from django.urls import path
from . import views

urlpatterns = [
    path('login', views.login_view, name='login'),
    path('calculator', views.calculator, name='calculator'),
    path('register', views.register, name='register'),
    path('programmer_day', views.programmer_day, name='programmer_day'),
]