from typing import Any

from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden, HttpResponseRedirect
from django.urls import reverse
from django.views.generic import ListView

from for_patients.models import Questions
from reviews.models import Review
from specialists.models import Reviews


class StaffOnlyModerationMixin(UserPassesTestMixin):
    """Ограничивает доступ к вьюхе модерации только суперпользователями, иначе возвращает 403."""

    def test_func(self) -> bool:
        return bool(self.request.user and self.request.user.is_superuser)

    def handle_no_permission(self) -> HttpResponse:
        return HttpResponseForbidden('Доступ запрещён')


class AnswersAdministrate(StaffOnlyModerationMixin, ListView):
    """Очередь модерации неотвеченных/непромодерированных вопросов пациентов."""

    template_name = 'moderation/answers_administrate.html'
    context_object_name = 'questions'

    def get_queryset(self) -> QuerySet[Questions]:
        return Questions.objects.filter(Q(answer_text=None), Q(moderation=False)).order_by('question_time')

    def get_success_url(self) -> str:
        return reverse('moderation:moderation_answers')

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        answer_text = request.POST.get('answer_text', '').strip()
        question_pk = request.POST.get('question_pk')
        if answer_text and question_pk:
            is_shown = 'is_shown' in request.POST
            Questions.objects.filter(id=question_pk).update(
                answer_text=answer_text, is_shown=is_shown, moderation=True,
            )
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ответы на вопросы'
        return context


class ReviewsAdministrate(StaffOnlyModerationMixin, ListView):
    """Очередь модерации неопубликованных отзывов на главной."""

    template_name = 'moderation/review_administrate.html'
    context_object_name = 'reviews'

    def get_queryset(self) -> QuerySet[Review]:
        return Review.objects.filter(moderation=False, is_shown=False).order_by('time_create')

    def get_success_url(self) -> str:
        return reverse('moderation:moderation_reviews')

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        action = request.POST.get('action')
        review_pk = request.POST.get('review_pk')
        if action == 'public' and review_pk:
            Review.objects.filter(id=review_pk).update(is_shown=True, moderation=True)
        elif action == 'delete' and review_pk:
            Review.objects.filter(id=review_pk).delete()
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Модерация отзывов'
        return context


class SpecialistReviewsAdministrate(StaffOnlyModerationMixin, ListView):
    """Очередь модерации неопубликованных отзывов о специалистах."""

    template_name = 'moderation/specialist_review_administrate.html'
    context_object_name = 'reviews'

    def get_queryset(self) -> QuerySet[Reviews]:
        return Reviews.objects.filter(moderation=False, is_shown=False).order_by('time_create')

    def get_success_url(self) -> str:
        return reverse('moderation:moderation_specialist_reviews')

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        action = request.POST.get('action')
        review_pk = request.POST.get('review_pk')
        if action == 'public' and review_pk:
            Reviews.objects.filter(id=review_pk).update(is_shown=True, moderation=True)
        elif action == 'delete' and review_pk:
            Reviews.objects.filter(id=review_pk).delete()
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Модерация отзывов специалистов'
        return context
