from django.test import TestCase
from django.urls import reverse

from .models import Review


class ReviewModelTests(TestCase):
    def test_str_includes_username_and_text(self) -> None:
        review = Review.objects.create(username='Иван', review_text='Отличная клиника')
        self.assertEqual(str(review), 'Иван: Отличная клиника')


class ReviewsViewTests(TestCase):
    def test_only_shown_and_rated_reviews_are_listed(self) -> None:
        Review.objects.create(username='A', review_text='ok', star=5, is_shown=True)
        Review.objects.create(username='B', review_text='hidden', star=5, is_shown=False)
        Review.objects.create(username='C', review_text='zero-star', star=0, is_shown=True)
        response = self.client.get(reverse('reviews:reviews'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['reviews']), 1)

    def test_valid_post_creates_review(self) -> None:
        response = self.client.post(reverse('reviews:reviews'), data={
            'username': 'Мария',
            'review_text': 'Спасибо за лечение',
            'star': '5',
        })
        self.assertEqual(response.status_code, 302)
        review = Review.objects.get(username='Мария')
        self.assertEqual(review.star, 5)
        self.assertFalse(review.is_shown)  # требуется модерация перед публикацией

    def test_post_with_non_numeric_star_is_rejected(self) -> None:
        response = self.client.post(reverse('reviews:reviews'), data={
            'username': 'Мария',
            'review_text': 'Спасибо за лечение',
            'star': 'not-a-number',
        })
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Review.objects.exists())

    def test_post_missing_required_fields_is_rejected(self) -> None:
        response = self.client.post(reverse('reviews:reviews'), data={'username': '', 'review_text': ''})
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Review.objects.exists())
