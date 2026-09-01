import json
import tempfile
from pathlib import Path

from django.test import TestCase
from django.urls import reverse

from .json_to_model import load_services, save_categories, save_services
from .models import Category, Service


class CategoryModelTests(TestCase):
    def test_str_returns_title(self) -> None:
        category = Category.objects.create(title='Терапия')
        self.assertEqual(str(category), 'Терапия')

    def test_title_must_be_unique(self) -> None:
        Category.objects.create(title='Терапия')
        with self.assertRaises(Exception):
            Category.objects.create(title='Терапия')


class ServiceModelTests(TestCase):
    def test_str_returns_service_name(self) -> None:
        category = Category.objects.create(title='Терапия')
        service = Service.objects.create(service_name='Пломба', service_price='2000', category=category)
        self.assertEqual(str(service), 'Пломба')

    def test_deleting_category_is_protected(self) -> None:
        category = Category.objects.create(title='Терапия')
        Service.objects.create(service_name='Пломба', service_price='2000', category=category)
        with self.assertRaises(Exception):
            category.delete()


class PriceListViewTests(TestCase):
    def test_price_list_renders_categories_and_services(self) -> None:
        category = Category.objects.create(title='Терапия')
        Service.objects.create(service_name='Пломба', service_price='2000', category=category)
        response = self.client.get(reverse('price:price'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['title'], 'Прайс лист')
        self.assertEqual(list(response.context['cat']), [category])
        self.assertEqual(response.context['serv'].count(), 1)


class JsonToModelTests(TestCase):
    def test_save_categories_creates_all_categories(self) -> None:
        save_categories()
        self.assertEqual(Category.objects.count(), 16)

    def test_load_and_save_services_assigns_correct_category(self) -> None:
        save_categories()
        data = {'data': [{'service': f'Услуга {i}', 'price': 100 + i} for i in range(126)]}
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f:
            json.dump(data, f)
            path = Path(f.name)
        try:
            rows = load_services(path)
            save_services(rows)
        finally:
            path.unlink()

        self.assertEqual(Service.objects.count(), 126)
        first_category = Category.objects.get(title='Консультационные приемы, гигиена')
        self.assertEqual(first_category.services.count(), 14)
        last_category = Category.objects.get(title='Пилинг для зубов пакет 25700')
        self.assertEqual(last_category.services.count(), 6)
