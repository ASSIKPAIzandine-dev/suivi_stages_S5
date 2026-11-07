from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from ..forms import CandidatureForm, StatutCandidatureForm
from ..models import Candidature, Etudiant, Offre
from django.contrib import messages

# from django.http import HttpRequest, HttpResponse
# from django.shortcuts import get_object_or_404, redirect, render
# from ..forms import CandidatureForm  # Adaptez l'import si nécessaire
# from ..models import Candidature, Etudiant, Offre


def candidater_offre(
    request: HttpRequest,
    offre_id: int,
    etudiant_id: int,
) -> HttpResponse:
    etudiant = get_object_or_404(Etudiant, pk=etudiant_id)
    offre = get_object_or_404(Offre, pk=offre_id)

    # 1. Vérification avant même de traiter le formulaire
    deja_candidat = Candidature.objects.filter(
        etudiant=etudiant, offre=offre
    ).exists()

    if deja_candidat:
        messages.error(
            request, "Vous avez déjà soumis une candidature pour cette offre."
        )
        return redirect("stages:detail_offre", offre.pk)

    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.offre = offre
            candidature.etudiant = etudiant
            candidature.save()

            messages.success(
                request, "Votre candidature a été enregistrée avec succès."
            )
            return redirect("stages:detail_offre", offre.pk)
    else:
        form = CandidatureForm()

    return render(
        request,
        "stages/candidature.html",
        {"offre": offre, "etudiant": etudiant, "form": form},
    )




def changer_statut_candidature(
    request: HttpRequest,
    candidature_id: int,
) -> HttpResponse:
    candidature = get_object_or_404(Candidature, pk=candidature_id)

    if request.method != "POST":
        return redirect("stages:detail_offre", candidature.offre_id)

    form = StatutCandidatureForm(request.POST, instance=candidature)

    if form.is_valid():
        form.save()

    return redirect("stages:detail_offre", candidature.offre_id)
