from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('formations/', views.formations_view, name='formations'),
    path('formation/<int:id>/', views.formation_detail_view, name='formation_detail'),
    path('inscription/<int:formation_id>/', views.inscription_view, name='inscription'),
    path('paiement/', views.paiement_view, name='paiement'),
    path('success/', views.success_page, name='success_page'),
    path('politique-confidentialite/', views.politique_confidentialite, name='politique_confidentialite'),
    path('presentation/', views.presentation_view, name='presentation'),
]

