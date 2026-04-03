from django.urls import path
from .import views



urlpatterns=[
    path('',views.homepage,name='homepage'),
    path('landingpage/',views.landingpage,name='landingpage'),
    path('logout',views.logout,name='logout')
]