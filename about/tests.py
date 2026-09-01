from django.test import TestCase
from django.urls import reverse

from .models import Gallery, GalleryImages, OurDocuments, OurFilesDocuments, Vacancies, Videos
from .test_utils import make_test_image


class GalleryModelTests(TestCase):
    def test_str_returns_title(self) -> None:
        gallery = Gallery.objects.create(title='Клиника', gallery_slug='clinic')
        self.assertEqual(str(gallery), 'Клиника')

    def test_get_absolute_url(self) -> None:
        gallery = Gallery.objects.create(title='Клиника', gallery_slug='clinic')
        self.assertEqual(gallery.get_absolute_url(), reverse('about:gallery_detail', kwargs={'gallery_slug': 'clinic'}))

    def test_gallery_slug_must_be_unique(self) -> None:
        Gallery.objects.create(title='A', gallery_slug='same-slug')
        with self.assertRaises(Exception):
            Gallery.objects.create(title='B', gallery_slug='same-slug')


class GalleryImagesModelTests(TestCase):
    def test_str_returns_parent_gallery(self) -> None:
        gallery = Gallery.objects.create(title='Клиника', gallery_slug='clinic')
        image = GalleryImages.objects.create(gallery=gallery, image=make_test_image())
        self.assertEqual(str(image), str(gallery))


class OurFilesDocumentsModelTests(TestCase):
    def test_filename_strips_directory(self) -> None:
        doc = OurFilesDocuments.objects.create(file=make_test_image(name='license.pdf'))
        # Хранилище может добавлять случайный суффикс, чтобы избежать конфликтов имён между запусками тестов,
        # поэтому проверяем важные части, а не точное имя файла.
        self.assertTrue(doc.filename().startswith('license'))
        self.assertTrue(doc.filename().endswith('.pdf'))
        self.assertNotIn('/', doc.filename())


class VacanciesModelTests(TestCase):
    def test_str_returns_title(self) -> None:
        vacancy = Vacancies.objects.create(title='Стоматолог', description='desc', requirements='req')
        self.assertEqual(str(vacancy), 'Стоматолог')


class VideosModelTests(TestCase):
    def test_str_returns_video_url(self) -> None:
        video = Videos.objects.create(video='https://example.com/video')
        self.assertEqual(str(video), 'https://example.com/video')


class AboutViewsTests(TestCase):
    def setUp(self) -> None:
        self.gallery = Gallery.objects.create(title='Клиника', gallery_slug='clinic')

    def test_gallery_list_status_and_title(self) -> None:
        response = self.client.get(reverse('about:gallery_list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Галерея')
        self.assertIn(self.gallery, response.context['gallery'])

    def test_gallery_detail_status_and_title(self) -> None:
        response = self.client.get(reverse('about:gallery_detail', kwargs={'gallery_slug': 'clinic'}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Клиника')

    def test_gallery_detail_404_for_unknown_slug(self) -> None:
        response = self.client.get(reverse('about:gallery_detail', kwargs={'gallery_slug': 'missing'}))
        self.assertEqual(response.status_code, 404)

    def test_vacancies_list(self) -> None:
        Vacancies.objects.create(title='Стоматолог', description='desc', requirements='req')
        response = self.client.get(reverse('about:vacancies'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Вакансии')

    def test_our_documents_list(self) -> None:
        OurDocuments.objects.create(image=make_test_image())
        OurFilesDocuments.objects.create(file=make_test_image(name='doc.pdf'))
        response = self.client.get(reverse('about:our_documents'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['docs']), 1)

    def test_contacts_view(self) -> None:
        response = self.client.get(reverse('about:contacts'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Контакты')

    def test_about_us_view(self) -> None:
        response = self.client.get(reverse('about:about_us'))
        self.assertEqual(response.status_code, 200)

    def test_for_partners_view(self) -> None:
        response = self.client.get(reverse('about:for_partners'))
        self.assertEqual(response.status_code, 200)

    def test_video_gallery_view(self) -> None:
        Videos.objects.create(video='https://example.com/video')
        response = self.client.get(reverse('about:videogallery'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Видеогалерея')
