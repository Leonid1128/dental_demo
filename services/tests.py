from django.test import TestCase
from django.urls import reverse

from about.test_utils import make_test_image

from .models import Event


class EventModelTests(TestCase):
    def test_str_includes_title_and_description(self) -> None:
        event = Event.objects.create(title='День здоровья', description='Открытые двери', photo=make_test_image())
        self.assertEqual(str(event), 'День здоровья Открытые двери')


class StaticServicePagesTests(TestCase):
    def test_all_static_service_pages_return_200(self) -> None:
        urls_and_titles = [
            ('services:orthodontics', 'Ортодонтия'),
            ('services:therapy', 'Терапия'),
            ('services:surgery', 'Хирургия'),
            ('services:orthopedics', 'Ортопедия'),
            ('services:prevention', 'Профилактика'),
        ]
        for url_name, expected_title in urls_and_titles:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.context['title'], expected_title)


class TrainingCenterViewTests(TestCase):
    def test_shows_newest_event_separately_from_others(self) -> None:
        Event.objects.create(title='Старое', description='d1', photo=make_test_image())
        newest = Event.objects.create(title='Новое', description='d2', photo=make_test_image())
        response = self.client.get(reverse('services:training'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['newest'], newest)
        self.assertEqual(response.context['events'].count(), 1)

    def test_does_not_crash_when_no_events_exist(self) -> None:
        response = self.client.get(reverse('services:training'))
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context['newest'])
        self.assertEqual(response.context['events'].count(), 0)
