from django.db import models
from .personne import Personne
from .competence import Competence

# from django.contrib.auth.models import User
# 2eme façopn de faire
from django.conf import settings


class Etudiant(Personne):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=False
    )
    matricule = models.CharField(max_length=20, unique=True)
    promotion = models.CharField(max_length=4)
    competences = models.ManyToManyField(Competence, related_name="etudiants")

    class Meta:
        ordering = ["nom", "prenom"]
        verbose_name = "etudiant"
        verbose_name_plural = "etudiants"
