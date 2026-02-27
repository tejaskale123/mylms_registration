from django.urls import path
from . import views

urlpatterns = [
    path('', views.registration, name='registration'),
    path('institute/', views.institute_page, name='institute_page'),
]