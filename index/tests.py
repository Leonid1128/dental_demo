from django.test import TestCase
from django.urls import reverse

from about.test_utils import make_test_image
from reviews.models import Review
from specialists.models import Specialist


class IndexViewTests(TestCase):
    def test_get_renders_home_page(self) -> None:
        response = self.client.get(reverse('index:index'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Dental Demo')

    def test_only_reviews_marked_on_main_are_shown(self) -> None:
        Review.objects.create(username='A', review_text='shown', star=5, is_on_main=True)
        Review.objects.create(username='B', review_text='hidden', star=5, is_on_main=False)
        response = self.client.get(reverse('index:index'))
        self.assertEqual(len(response.context['reviews']), 1)

    def test_only_specialists_marked_on_main_are_shown(self) -> None:
        Specialist.objects.create(
            first_name='A', last_name='B', patronymic='C', photo=make_test_image(),
            specialization='Терапевт', diplomas='МГМСУ', specialist_slug='a-b', is_on_main=True,
        )
        Specialist.objects.create(
            first_name='D', last_name='E', patronymic='F', photo=make_test_image(),
            specialization='Терапевт', diplomas='МГМСУ', specialist_slug='d-e', is_on_main=False,
        )
        response = self.client.get(reverse('index:index'))
        self.assertEqual(len(response.context['specialists']), 1)

    def test_valid_post_creates_review(self) -> None:
        response = self.client.post(reverse('index:index'), data={
            'username': 'Ольга', 'review_text': 'Прекрасная клиника', 'star': '5',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Review.objects.filter(username='Ольга').exists())

    def test_post_with_invalid_star_does_not_create_review(self) -> None:
        response = self.client.post(reverse('index:index'), data={
            'username': 'Ольга', 'review_text': 'Прекрасная клиника', 'star': 'oops',
        })
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Review.objects.exists())
