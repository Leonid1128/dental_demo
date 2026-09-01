from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from services.models import Event


def orthodontics_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'services/orthodontics.html', {'title': "Ортодонтия"})


def therapy_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'services/therapy.html', {'title': "Терапия"})


def surgery_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'services/surgery.html', {'title': "Хирургия"})


def orthopedics_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'services/orthopedics.html', {'title': "Ортопедия"})


def prevention_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'services/prevention.html', {'title': "Профилактика"})


def training_center_view(request: HttpRequest) -> HttpResponse:
    """Показывает последнее мероприятие учебного центра и список более старых."""
    newest = Event.objects.order_by('-create_time', '-id').first()
    older_events = Event.objects.exclude(id=newest.id) if newest else Event.objects.none()
    return render(request, 'services/training_center.html', {
        'title': "Учебный центр",
        'newest': newest,
        'events': older_events,
    })
