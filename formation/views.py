from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# ❌ Avant — import incomplet
from .models import Formation, Inscription

# ✅ Après — tous les modèles nécessaires
from .models import Formation, Session, Etudiant, Inscription, Paiement, Payment, Formateur # adapte selon tes formulaires


# ══════════════════════════════════════════════
#  PAGES PRINCIPALES
# ══════════════════════════════════════════════

def home_view(request):
    formations = Formation.objects.all()[:3]   # 3 formations en vedette
    return render(request, 'formation/home.html', {'formations': formations})


def presentation_view(request):
    """Page À propos / Présentation de KRAAK."""
    return render(request, 'formation/presentation.html')


def services_view(request):
    """Page Services de KRAAK."""
    return render(request, 'formation/services.html')


def evenements_view(request):
    """Page Événements et calendrier."""
    return render(request, 'formation/evenements.html')


def contact_view(request):
    """Page Contact avec formulaire."""
    if request.method == 'POST':
        # Traitement du formulaire de contact
        nom     = request.POST.get('nom', '').strip()
        email   = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        if nom and email and message:
            # TODO : envoyer un email ou enregistrer en BDD
            messages.success(request, 'Votre message a bien été envoyé. Nous vous répondrons sous 24h.')
            return redirect('contact')
        else:
            messages.error(request, 'Veuillez remplir tous les champs.')

    return render(request, 'formation/contact.html')


# ══════════════════════════════════════════════
#  FORMATIONS
# ══════════════════════════════════════════════

def formations_view(request):
    formations = Formation.objects.all()
    return render(request, 'formation/formations.html', {'formations': formations})


def formation_detail_view(request, id):
    formation = get_object_or_404(Formation, id=id)

    # Formations similaires — pas de catégorie, on prend juste les autres
    formations_similaires = Formation.objects.exclude(id=id)[:3]

    # Sessions disponibles pour cette formation
    sessions = Session.objects.filter(formation=formation)

    return render(request, 'formation/formation_detail.html', {
        'formation': formation,
        'formations_similaires': formations_similaires,
        'sessions': sessions,
    })

# ══════════════════════════════════════════════
#  INSCRIPTION
# ══════════════════════════════════════════════

def inscription_view(request, formation_id):
    formation = get_object_or_404(Formation, id=formation_id)

    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            inscription = form.save(commit=False)
            inscription.formation = formation
            inscription.save()
            messages.success(request, 'Votre inscription a bien été enregistrée !')
            return redirect('success_page')
    else:
        form = InscriptionForm()

    return render(request, 'formation/inscription.html', {
        'form': form,
        'formation': formation,
    })


# ══════════════════════════════════════════════
#  PAIEMENT
# ══════════════════════════════════════════════

def paiement_view(request):
    error = None

    if request.method == 'POST':
        nom     = request.POST.get('nom', '').strip()
        montant = request.POST.get('montant', '').strip()
        methode = request.POST.get('methode', '')

        if not nom or not montant:
            error = 'Veuillez remplir tous les champs obligatoires.'
        else:
            try:
                montant_int = int(montant)
                if montant_int < 1000:
                    error = 'Le montant minimum est de 1 000 FCFA.'
                else:
                    # TODO : intégrer la passerelle de paiement (CinetPay, Wave, etc.)
                    return redirect('success_page')
            except ValueError:
                error = 'Le montant saisi est invalide.'

    return render(request, 'formation/paiement.html', {'error': error})


def success_page(request):
    """Page de confirmation après paiement ou inscription."""
    return render(request, 'formation/success.html')


# ══════════════════════════════════════════════
#  ASSISTANCE & POLITIQUE
# ══════════════════════════════════════════════

def assistance(request):
    return render(request, 'formation/contact.html')


def politique_confidentialite(request):
    return render(request, 'formation/politique.html')


# ══════════════════════════════════════════════
#  AUTHENTIFICATION
# ══════════════════════════════════════════════

def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error = 'Identifiants incorrects. Veuillez réessayer.'

    return render(request, 'login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('home')