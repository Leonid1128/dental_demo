from django import template

from for_patients.models import Questions
from reviews.models import Review
from specialists.models import Reviews

register = template.Library()


@register.simple_tag()
def reviews_count() -> int:
    """Количество отзывов на главной, ожидающих модерации."""
    return Review.objects.filter(moderation=False).count()


@register.simple_tag()
def reviews_specialist_count() -> int:
    """Количество отзывов о специалистах, ожидающих модерации."""
    return Reviews.objects.filter(moderation=False).count()


@register.simple_tag()
def questions_count() -> int:
    """Количество вопросов пациентов, ожидающих модерации."""
    return Questions.objects.filter(moderation=False).count()
