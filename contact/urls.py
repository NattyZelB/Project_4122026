from django.urls import path
from contact import views

urlpatterns = [

     path('inquiry', views.inquiry, name='inquiry'),

    ]