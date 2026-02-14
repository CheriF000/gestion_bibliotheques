from django.db import models
from django.utils import timezone


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)

    def __str__(self):
        return self.titre

    @property
    def est_disponible(self):
        emprunts_en_cours = self.emprunts.filter(date_retour__isnull=True)
        return not emprunts_en_cours.exists()

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"


class Emprunt(models.Model):
    date_emprunt = models.DateField(default=timezone.now)
    date_retour = models.DateField(null=True, blank=True)
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')

    def __str__(self):
        return f"Emprunt de {self.livre.titre} le {self.date_emprunt}"

    class Meta:
        verbose_name = "Emprunt"
        verbose_name_plural = "Emprunts"
        ordering = ['-date_emprunt']
