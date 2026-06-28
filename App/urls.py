from django.contrib import admin
from django.urls import path
from App import views

urlpatterns = [
    path('',views.home,name='home'),
    path('spots',views.spots,name='spots'),
    path('register_spot',views.register_spot,name='register_spot'),
    path('about',views.about,name='about')
]