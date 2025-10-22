from django.contrib import admin
from .models import Utilisateur, Formateur, Formation, Session, Etudiant, Inscription, Paiement, Comptabilite

class InscriptionInline(admin.TabularInline):
    model = Inscription
    extra = 1
class PaiementInline(admin.TabularInline):
    model = Paiement 
    extra = 1 
    
class SessionAdmin(admin.ModelAdmin):
    list_display = ('formation', 'formateur', 'date_debut', 'date_fin', 'lieu')
    inlines = [InscriptionInline]
    
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'session', 'date_inscription', 'statut')
    inlines = [PaiementInline]


# Enregistrer chaque modèle pour qu'il apparaisse dans l'admin
admin.site.register(Utilisateur)
admin.site.register(Formateur)
admin.site.register(Formation)
admin.site.register(Session)
admin.site.register(Etudiant)
admin.site.register(Inscription)
admin.site.register(Paiement)
admin.site.register(Comptabilite)
