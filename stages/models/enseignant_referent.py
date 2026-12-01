from django.db import models
from .personne import Personne
from django.conf import settings


class EnseignantReferent(Personne):
    user = models.OneToOneField(
               settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=False
       )
    class Meta:
        ordering = ["nom", "prenom"]
        verbose_name = "enseignant"
        verbose_name_plural = "enseignants"
