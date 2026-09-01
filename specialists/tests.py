from django.test import TestCase
from django.urls import reverse

from about.test_utils import make_test_image

from .models import Certificates, Reviews, Specialist


def make_specialist(**overrides) -> Specialist:
    defaults = dict(
        first_name='Иван', last_name='Иванов', patronymic='Иванович',
        photo=make_test_image(), specialization='Терапевт', diplomas='МГМСУ',
        specialist_slug='ivanov',
    )
    defaults.update(overrides)
    return Specialist.objects.create(**defaults)


class SpecialistModelTests(TestCase):
    def test_str_includes_full_name(self) -> None:
        specialist = make_specialist()
        self.assertEqual(str(specialist), 'Иванов Иван Иванович')

    def test_get_absolute_url(self) -> None:
        specialist = make_specialist()
        self.assertEqual(
            specialist.get_absolute_url(),
            reverse('specialists:specialist_detail', kwargs={'specialist_slug': 'ivanov'}),
        )


class CertificatesModelTests(TestCase):
    def test_str_includes_specialist_name(self) -> None:
        specialist = make_specialist()
        certificate = Certificates.objects.create(image=make_test_image(), specialist=specialist)
        self.assertIn('Иван', str(certificate))


class ReviewsModelTests(TestCase):
    def test_str_includes_specialist_name_and_text(self) -> None:
        specialist = make_specialist()
        review = Reviews.objects.create(username='Пётр', review_text='Отлично', specialist=specialist)
        self.assertIn('Отлично', str(review))


class SpecialistListViewTests(TestCase):
    def test_returns_404_when_no_specialists(self) -> None:
        response = self.client.get(reverse('specialists:specialist_list'))
        self.assertEqual(response.status_code, 404)

    def test_lists_specialists(self) -> None:
        make_specialist()
        response = self.client.get(reverse('specialists:specialist_list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Наши специалисты')


class SpecialistDetailViewTests(TestCase):
    def setUp(self) -> None:
        self.specialist = make_specialist()

    def test_get_detail_page(self) -> None:
        response = self.client.get(reverse('specialists:specialist_detail', kwargs={'specialist_slug': 'ivanov'}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Иванов Иван')

    def test_only_shown_reviews_are_listed(self) -> None:
        Reviews.objects.create(username='A', review_text='shown', specialist=self.specialist, is_shown=True)
        Reviews.objects.create(username='B', review_text='hidden', specialist=self.specialist, is_shown=False)
        response = self.client.get(reverse('specialists:specialist_detail', kwargs={'specialist_slug': 'ivanov'}))
        self.assertEqual(response.context['reviews'].count(), 1)

    def test_valid_post_creates_review_pending_moderation(self) -> None:
        response = self.client.post(
            reverse('specialists:specialist_detail', kwargs={'specialist_slug': 'ivanov'}),
            data={'username': 'Пётр', 'review_text': 'Спасибо!'},
        )
        self.assertEqual(response.status_code, 302)
        review = Reviews.objects.get(username='Пётр')
        self.assertFalse(review.is_shown)

    def test_invalid_post_does_not_create_review(self) -> None:
        response = self.client.post(
            reverse('specialists:specialist_detail', kwargs={'specialist_slug': 'ivanov'}),
            data={'username': '', 'review_text': ''},
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Reviews.objects.exists())
