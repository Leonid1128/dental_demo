from typing import Any

from django.contrib import messages
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.views.generic import DetailView, ListView
from django.views.generic.edit import FormMixin

from .forms import AddReview
from .models import Reviews, Specialist


class SpecialistList(ListView):
    """Список всех специалистов, новые отображаются первыми."""

    model = Specialist
    template_name = 'specialists/specialist_list.html'
    context_object_name = 'specialists'
    allow_empty = False

    def get_queryset(self) -> QuerySet[Specialist]:
        return Specialist.objects.order_by('-id')

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Наши специалисты'
        return context


class SpecialistDetail(FormMixin, DetailView):
    """Страница профиля специалиста с опубликованными отзывами и формой отзыва."""

    model = Specialist
    template_name = 'specialists/specialist.html'
    context_object_name = 'specialist'
    slug_field = 'specialist_slug'
    slug_url_kwarg = 'specialist_slug'
    form_class = AddReview

    def get_success_url(self) -> str:
        return reverse('specialists:specialist_detail', kwargs={'specialist_slug': self.object.specialist_slug})

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            Reviews.objects.create(specialist=self.object, **form.cleaned_data)
            messages.success(request, 'Комментарий оставлен')
            return self.form_valid(form)
        messages.error(request, 'Произошла ошибка')
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        specialist: Specialist = context['specialist']
        context['title'] = f'{specialist.last_name} {specialist.first_name}'
        context['form'] = self.form_class
        context['reviews'] = specialist.reviews.filter(is_shown=True)
        return context
