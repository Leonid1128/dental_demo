from typing import Any

from django.contrib import messages
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.views.generic import ListView
from django.views.generic.edit import FormMixin

from reviews.forms import ReviewForm
from reviews.models import Review


class ReviewsView(FormMixin, ListView):
    """Список опубликованных отзывов и форма для отправки нового."""

    template_name = 'reviews/review_list.html'
    context_object_name = 'reviews'
    form_class = ReviewForm

    def get_queryset(self) -> QuerySet[Review]:
        return Review.objects.filter(Q(is_shown=True), ~Q(star=0))

    def get_success_url(self) -> str:
        return reverse('reviews:reviews')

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
        context['title'] = 'Отзывы'
        return context
