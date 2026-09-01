from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def page_not_found_view(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Кастомная страница 404 (регистрируется как `handler404`)."""
    return render(request, 'index/404.html', status=404)
