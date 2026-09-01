from typing import Any

from django.contrib import messages
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.views.generic import TemplateView
from django.views.generic.edit import FormMixin

from reviews.forms import ReviewForm
from reviews.models import Review
from specialists.models import Specialist


class IndexView(TemplateView, FormMixin):
    """Главная страница: последние отзывы, рекомендуемые специалисты и форма отзыва."""

    template_name = 'index/index.html'
    form_class = ReviewForm

    def get_success_url(self) -> str:
        return reverse('index:index')

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        form = self.get_form()
        if not form.is_valid():
            messages.error(request, 'Произошла ошибка')
            return HttpResponseRedirect(self.get_success_url())

        star = request.POST.get('star', '0')
        if not star.isdigit():
            messages.error(request, 'Произошла ошибка')
            return HttpResponseRedirect(self.get_success_url())

        Review.objects.create(
            username=form.cleaned_data['username'],
            review_text=form.cleaned_data['review_text'],
            star=int(star),
        )
        messages.success(request, 'Комментарий оставлен')
        return self.form_valid(form)

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Dental Demo'
        context['specialists'] = list(reversed(Specialist.objects.filter(is_on_main=True)[:4]))
        context['reviews'] = Review.objects.filter(is_on_main=True)[:2]
        context['form'] = self.form_class
        return context
