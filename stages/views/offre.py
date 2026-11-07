from django.shortcuts import get_object_or_404, render, redirect
from stages.models import Offre
from .entreprise import Entreprise
from stages.models.competence import Competence
from django.http import HttpResponse
from stages.forms import OffreForm


def liste_offres(request):
    offres = Offre.objects.select_related("entreprise").prefetch_related("competences")
    return render(
        request,
        "stages/liste_offres.html",
        {"offres": offres},
    )


def detail_offre(request, pk):
    offre = get_object_or_404(
        Offre.objects.select_related("entreprise").prefetch_related(
            "competences",
            "candidatures",
            "candidatures__etudiant",
        ),
        pk=pk,
    )
    return render(
        request,
        "stages/detail_offre.html",
        {"offre": offre, "candidatures_nb": offre.candidatures.count()},
    )



def publier_offre(request: HttpRequest, entreprise_id: int) -> HttpResponse:
    entreprise = get_object_or_404(
        Entreprise,
        pk=entreprise_id,
    )
    # competences = Competence.objects.all()
    if request.method == "POST":

        ##print(request.POST)
        # print(request.POST.getlist("competences"))

        form = OffreForm(request.POST)
        if form.is_valid():
            offre = form.save(commit=False)
            offre.entreprise = entreprise

            offre.save()
            form.save_m2m()
            return redirect("stages:detail_offre", offre.pk)

        # offre = Offre.objects.create(
        #     entreprise=entreprise,
        #     titre=request.POST["titre"],
        #     description=request.POST["description"],
        #     date_debut=request.POST["date_debut"],
        #     date_fin=request.POST["date_fin"],
        #     nb_places=request.POST["nb_places"],
        # )
        # return HttpResponse("Offre publiée")
        else:
            form = OffreForm()
        return render(
            request,
            "stages/publier_offre.html",
            {"entreprise": entreprise, "form": form},
            
        )
