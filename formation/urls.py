from django.urls import path
from . import views

urlpatterns = [

    # ── Pages principales ──────────────────────────────────────────────
    path('', views.home_view, name='home'),
    path('presentation/', views.presentation_view, name='about'),          # ← renommé 'about' pour matcher les templates
    path('services/', views.services_view, name='services'),               # ← à créer dans views.py
    path('evenements/', views.evenements_view, name='evenements'),         # ← à créer dans views.py
    path('contact/', views.contact_view, name='contact'),                  # ← à créer dans views.py

    # ── Formations ────────────────────────────────────────────────────
    path('formations/', views.formations_view, name='formations'),
    path('formation/<int:id>/', views.formation_detail_view, name='formation_detail'),

    # ── Inscription & Paiement ────────────────────────────────────────
    path('inscription/', views.inscription_view, name='inscription_generale'),
    path('inscription/<int:formation_id>/', views.inscription_view, name='inscription'),
    path('paiement/', views.paiement_view, name='paiement'),
    path('paiement/succes/', views.success_page, name='success_page'),

    # ── Assistance & Politique ────────────────────────────────────────
    path('assistance/', views.assistance, name='assistance'),
    path('politique-confidentialite/', views.politique_confidentialite, name='politique'),  # ← renommé 'politique'

    # ── Authentification ──────────────────────────────────────────────
    path('connexion/', views.login_view, name='login'),                    # ← à créer dans views.py

]