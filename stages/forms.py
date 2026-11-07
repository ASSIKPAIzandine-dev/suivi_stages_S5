from django import forms
from .models import Offre
from .models import Candidature

class OffreForm(forms.Form):
    class Meta:
        model = Offre
        fields = ("titre", "description", "date_debut", "date_fin", "nb_places")
        


class CandidatureForm(forms.ModelForm):
    class Meta:
        model = Candidature
        fields = ()


class StatutCandidatureForm(forms.ModelForm):
    class Meta:
        model = Candidature
        fields = ("statut",)
