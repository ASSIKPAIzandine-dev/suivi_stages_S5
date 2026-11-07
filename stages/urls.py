from django.urls import path
from . import views

app_name = "stages"

urlpatterns = [
    path("entreprises/", views.liste_entreprises, name="liste_entreprises"),
    path(
        "offres/publier/<int:entreprise_id>/", views.publier_offre, name="publier_offre"
    ),
    # path(
    #     "candidatures/<int:etudiant_id>/<int:offre_id>/candidater/",
    #     views.candidater_offre,
    #     name="candidater_offre",
    # ),
    path("offres/", views.liste_offres, name="liste_offres"),
    path("offres/<int:pk>/", views.detail_offre, name="detail_offre"),
    path("entreprises/<int:pk>/", views.detail_entreprise, name="detail_entreprise"),
    
     path(
        "candidatures/<int:offre_id>/<int:etudiant_id>/candidater",
        views.candidater_offre,
        name="candidater_offre",
    ),
    path(
        "candidatures/<int:candidature_id>/changer_statut",
        views.changer_statut_candidature,
        name="changer_statut_candidature",
    ),
]

