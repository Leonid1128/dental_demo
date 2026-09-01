from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .models import Category, Service


def price_list(request: HttpRequest) -> HttpResponse:
    """Отображает полный прайс-лист, сгруппированный по категориям."""
    categories: QuerySet[Category] = Category.objects.all()
    services: QuerySet[Service] = Service.objects.select_related('category').all()
    return render(request, 'price/price.html', {
        'cat': categories,
        'serv': services,
        'title': 'Прайс лист',
    })
