from django.db import models
from .personne import Personne
from .entreprise import Entreprise
from django.conf import settings


class TuteurEntreprise(Personne):
    user = models.OneToOneField(
            settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=False
        )
    entreprise = models.ForeignKey(
        Entreprise, on_delete=models.PROTECT, related_name="tuteurs"
    )
    

    class Meta:
        ordering = ["nom", "prenom"]
        verbose_name = "tuteur"
        verbose_name_plural = "tuteurs"
