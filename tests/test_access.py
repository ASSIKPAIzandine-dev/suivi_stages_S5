from django.urls import reverse
from stages.models import Candidature

def test_un_anonyme_est_renvoyé_à_la_connexion(client, offre, etudiants):
    etudiant = etudiants[0]
    response = client.post(reverse(
        "stages:candidater_offre",args=[offre.pk,etudiant.pk]
    ),)
    
    assert response.status_code == 302
    assert response.headers["Location"] == "/accounts/login"
    assert not Candidature.objects.exists()
    
    
    
