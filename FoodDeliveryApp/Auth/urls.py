
from django.urls import path,include
from .import views
urlpatterns = [

    path('loginu/', views.loginu,name='loginu'),
    path('registeru/',views.registeru,name='registeru'),
    path('logoutu/',views.logoutu,name='logoutu')
    
]