
from django.urls import path

from pages import views

urlpatterns = [
    path('', views.home_En, name='home_En'),
    path('about_En', views.about_En, name='about_En'),
    path('services_En', views.services_En, name='services_En'),
    path('solutions_En', views.solutions_En, name='solutions_En'),
    path('support_En', views.support_En, name='support_En'),
    path('projects_En', views.projects_En, name='projects_En'),
    path('contact_En', views.contact_En, name='contact_En'),

    path('home_Fr', views.home_Fr, name='home_Fr'),
    path('about_Fr', views.about_Fr, name='about_Fr'),
    path('services_Fr', views.services_Fr, name='services_Fr'),
    path('solutions_Fr', views.solutions_Fr, name='solutions_Fr'),
    path('support_Fr', views.support_Fr, name='support_Fr'),
    path('projects_Fr', views.projects_Fr, name='projects_Fr'),
    path('contact_Fr', views.contact_Fr, name='contact_Fr'),

    path('home_Nl', views.home_Nl, name='home_Nl'),
    path('about_Nl', views.about_Nl, name='about_Nl'),
    path('services_Nl', views.services_Nl, name='services_Nl'),
    path('solutions_Nl', views.solutions_Nl, name='solutions_Nl'),
    path('support_Nl', views.support_Nl, name='support_Nl'),
    path('projects_Nl', views.projects_Nl, name='projects_Nl'),
    path('contact_Nl', views.contact_Nl, name='contact_Nl'),

]