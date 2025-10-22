from django.shortcuts import render, redirect, get_object_or_404
from .models import Formation, Etudiant, Inscription, Session
from .forms import InscriptionForm
from django.contrib import messages
from .models import Payment

# Tu peux créer un modèle Payment si tu veux stocker l’historique
from .models import Payment


def home_view(request):
    return render(request, 'formation/home.html')

def formations_view(request):
    formations = Formation.objects.all()
    return render(request, 'formation/formations.html', {'formations': formations})

def formation_detail_view(request, id):
    formation = get_object_or_404(Formation, id=id)
    return render(request, 'formation/formation_detail.html', {'formation': formation})

def inscription_view(request, formation_id=None):
    session = None

    # 🔹 Si on reçoit une formation, on récupère la session liée
    if formation_id:
        session = Session.objects.filter(formation_id=formation_id).first()

    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            matricule = form.cleaned_data['matricule']

            # 🔹 Créer ou récupérer l’étudiant
            etudiant, created = Etudiant.objects.get_or_create(
                matricule=matricule,
                defaults={
                    'nom': form.cleaned_data['nom'],
                    'prenom': form.cleaned_data['prenom'],
                    'telephone': form.cleaned_data['telephone'],
                    'adresse': form.cleaned_data['adresse']
                }
            )

            # ✅ Récupération correcte de la session sélectionnée
            session_id = form.cleaned_data['session'].id if hasattr(form.cleaned_data['session'], 'id') else form.cleaned_data['session']
            session_selectionnee = get_object_or_404(Session, id=session_id)

            # 🔹 Vérifier si l’étudiant est déjà inscrit à cette session
            deja_inscrit = Inscription.objects.filter(
                etudiant=etudiant,
                session=session_selectionnee
            ).exists()

            if deja_inscrit:
                form.add_error(None, "⚠️ Cet étudiant est déjà inscrit à cette session.")
            else:
                Inscription.objects.create(
                    etudiant=etudiant,
                    session=session_selectionnee
                )
                return redirect('success_page')
    else:
        # Préremplir la session si disponible
        if session:
            form = InscriptionForm(initial={'session': session})
        else:
            form = InscriptionForm()

    return render(request, 'formation/inscription.html', {'form': form, 'session': session})

def success_page(request):
    return render(request, 'formation/success.html')


def paiement_view(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        montant = request.POST.get('montant')
        methode = request.POST.get('methode')
        momo_number = request.POST.get('momo_number')

        # ✅ Validation simple
        if not nom or not montant:
            return render(request, 'formation/paiement.html', {'error': "Veuillez remplir tous les champs."})

        if methode == 'momo' and not momo_number:
            return render(request, 'formation/paiement.html', {'error': "Veuillez entrer votre numéro Mobile Money."})

        # Ici, tu appellerais l'API Mobile Money (Orange / Moov / MTN) en sandbox
        # Pour le test, nous allons simuler le paiement
        paiement_reussi = False

        if methode == 'momo':
            # Simulation : Si le numéro commence par 225, paiement réussi
            if momo_number.startswith('225'):
                paiement_reussi = True
            else:
                paiement_reussi = False
        elif methode == 'carte':
            # Simulation paiement carte
            paiement_reussi = True  # toujours vrai pour test

        # 🔹 Enregistrer le paiement dans la base
        Payment.objects.create(
            nom=nom,
            montant=montant,
            methode=methode,
            numero_momo=momo_number if methode == 'momo' else None,
            statut='Réussi' if paiement_reussi else 'Échoué'
        )

        if paiement_reussi:
            messages.success(request, "Paiement effectué avec succès ! ✅")
            return redirect('success_page')  # ou une page de confirmation
        else:
            return render(request, 'formation/paiement.html', {'error': "Le paiement a échoué. Veuillez réessayer."})

    return render(request, 'formation/paiement.html')


def politique_confidentialite(request):
    return render(request, 'formation/politique_confidentialite.html')

def presentation_view(request):
    return render(request, 'formation/presentation.html')