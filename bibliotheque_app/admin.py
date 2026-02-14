from django.contrib import admin
from .models import Livre, Emprunt


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'auteur', 'isbn', 'est_disponible')
    search_fields = ('titre', 'auteur', 'isbn')
    list_filter = ('auteur',)


@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ('id', 'livre', 'date_emprunt', 'date_retour')
    list_filter = ('date_emprunt', 'date_retour')
    search_fields = ('livre__titre',)
