from django.http import HttpResponse, Http404
from django.shortcuts import render

from .models import Speciality


def Home(request, n):
    return HttpResponse(f'Hello {n}, welcome to the Home page!')


def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(
        request, 'accounts/list_specialty.html',
        {'sp': specialties}
    )


def DetailsSpecialty(request, id):
    try:
        specialty = Speciality.objects.get(pk=id)
    except Speciality.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,
                  'accounts/details_specialty.html',
                  {'specialty': specialty})