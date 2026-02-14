from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Count
from .models import Livre, Emprunt
from .forms import LivreForm, EmpruntForm


def accueil(request):
    total_livres = Livre.objects.count()

    livres_disponibles = sum(1 for livre in Livre.objects.all() if livre.est_disponible)

    auteur_top = Livre.objects.values('auteur').annotate(
        nb_livres=Count('id')
    ).order_by('-nb_livres').first()

    context = {
        'total_livres': total_livres,
        'livres_disponibles': livres_disponibles,
        'auteur_top': auteur_top,
    }
    return render(request, 'bibliotheque_app/accueil.html', context)


def liste_livres(request):
    livres_list = Livre.objects.all().order_by('titre')

    paginator = Paginator(livres_list, 5)
    page_number = request.GET.get('page')
    livres = paginator.get_page(page_number)

    return render(request, 'bibliotheque_app/livres/liste.html', {'livres': livres})


def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre ajouté avec succès !')
            return redirect('liste_livres')
    else:
        form = LivreForm()
    return render(request, 'bibliotheque_app/livres/form.html', {'form': form, 'action': 'Ajouter'})


def modifier_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre modifié avec succès !')
            return redirect('liste_livres')
    else:
        form = LivreForm(instance=livre)
    return render(request, 'bibliotheque_app/livres/form.html', {'form': form, 'action': 'Modifier'})


def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    if request.method == 'POST':
        livre.delete()
        messages.success(request, 'Livre supprimé avec succès !')
        return redirect('liste_livres')
    return render(request, 'bibliotheque_app/livres/confirmer_suppression.html', {'livre': livre})


def liste_emprunts(request):
    emprunts_list = Emprunt.objects.all().select_related('livre')

    paginator = Paginator(emprunts_list, 5)
    page_number = request.GET.get('page')
    emprunts = paginator.get_page(page_number)

    return render(request, 'bibliotheque_app/emprunts/liste.html', {'emprunts': emprunts})


def ajouter_emprunt(request):
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt ajouté avec succès !')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm()
    return render(request, 'bibliotheque_app/emprunts/form.html', {'form': form, 'action': 'Ajouter'})


def modifier_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        form = EmpruntForm(request.POST, instance=emprunt)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt modifié avec succès !')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm(instance=emprunt)
    return render(request, 'bibliotheque_app/emprunts/form.html', {'form': form, 'action': 'Modifier'})


def supprimer_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        emprunt.delete()
        messages.success(request, 'Emprunt supprimé avec succès !')
        return redirect('liste_emprunts')
    return render(request, 'bibliotheque_app/emprunts/confirmer_suppression.html', {'emprunt': emprunt})
