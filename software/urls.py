from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='software-home'),
    path('terms-of-service/', views.terms_of_service, name='software-terms_of_service'),
    path('privacy-policy/', views.privacy_policy, name='software-privacy_policy'),
]