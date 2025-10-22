from  django.db import models
from  django import forms
    

# Create your models here.

class Utilisateur(models.Model):
    username = models.CharField(max_length=50)
    mot_de_passe = models.CharField(max_length=128)
    ROLE_CHOICES = [
         ('admin', 'Administrateur'),
         ('formateur', 'Formateur'),
        ('secretaire', 'Secrétaire'),        
               
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    email = models.EmailField()
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.username
    
class Formateur(models.Model):
    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    specialite = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    email = models.EmailField()
    
    def __str__(self):
        return f"{self.nom} {self.prenom}"
    

class Formation(models.Model):
    titre = models.CharField(max_length=255)
    description = models.TextField()
    durée = models.IntegerField()
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='formations/', null=True, blank=True)

    def __str__(self):
        return self.titre


class Session(models.Model) :
   formation = models.ForeignKey(Formation, on_delete=models.CASCADE) 
   formateur = models.ForeignKey(Formateur, on_delete=models.CASCADE)
   date_debut = models.DateField()
   date_fin = models.DateField
   lieu = models.CharField(max_length=100)
   
   def __str__(self):
       return f"{self.formation.titre} - {self.date_debut}"
   
class Etudiant(models.Model) :
    nom = models.CharField(max_length=50)   
    prenom = models.CharField(max_length=50)  
    matricule = models.CharField(max_length=20, unique=True)
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    
    def __str__(self):
        return f"{self.nom} {self.prenom}"


class Inscription(models.Model):
    etudiant = models.ForeignKey('Etudiant', on_delete=models.CASCADE)
    session = models.ForeignKey('Session', on_delete=models.CASCADE)
    date_inscription = models.DateField(auto_now_add=True)

    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('validee', 'Validée'),
        ('annulee', 'Annulée'),
    ]

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente'
    )

    def __str__(self):
        return f"{self.etudiant} - {self.session} ({self.statut})"

class Paiement(models.Model):
    inscription = models.ForeignKey(Inscription, on_delete=models.CASCADE)
    date_paiement = models.DateField(auto_now_add=True)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    mode_paiement_choices = [
        ('espece', 'Espèce'),
        ('virement', 'Virement'),
        ('mobile_money', 'Mobile Money')
    ]
    mode_paiement = models.CharField(max_length=20, choices=mode_paiement_choices)

    def __str__(self):
        return f"{self.inscription} - {self.montant}"

class Comptabilite(models.Model):
    periode = models.CharField(max_length=50)
    total_recettes = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_depenses = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    solde = models.DecimalField(max_digits=15, decimal_places=2, default=0)

    def __str__(self):
        return f"Comptabilité {self.periode}"
# models.py

class Payment(models.Model):
    nom = models.CharField(max_length=100)
    montant = models.DecimalField(max_digits=10, decimal_places=0)
    methode = models.CharField(max_length=20)
    numero_momo = models.CharField(max_length=20, null=True, blank=True)
    statut = models.CharField(max_length=20)
    date_paiement = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} - {self.methode} - {self.statut}"
 
    

