"""Разовый скрипт миграции данных: загружает price/services.json в БД.

Оставлен как отдельный скрипт (запуск через `python manage.py shell` или
миграцию данных), а не оформлен как формальная миграция, поскольку это
утилита наполнения демо-данными, а не изменение схемы.
"""
import json
from pathlib import Path
from typing import TypedDict

from .models import Category, Service

CATEGORIES: list[str] = [
    "Консультационные приемы, гигиена",
    "Терапия",
    "Хирургия",
    "Имплантация пакет",
    "Имплантация",
    "Ортопедия. Диагностика(пакет):\t11200",
    "Временное протезирование",
    "Постоянные коронки",
    "Съёмные протезы",
    "Коронки на импланты, зубы",
    "Ортодонтия",
    "Ортодонтическая коррекция с применением брекет-систем. от 95000 до 220000",
    "Ортодонтическая коррекция с применением элайнеров Инвизиолайн от 160000 до 310000",
    "Отбеливание профессиональное ZOOM пакет: от 32000 до 34000",
    "Отбеливание домашнее пакет: 14800",
    "Пилинг для зубов пакет 25700",
]

CATEGORY_RANGES: list[tuple[int, int, int]] = [
    (0, 0, 14),
    (1, 14, 34),
    (2, 34, 42),
    (3, 42, 50),
    (4, 50, 64),
    (5, 64, 69),
    (6, 69, 73),
    (7, 73, 76),
    (8, 76, 83),
    (9, 83, 89),
    (10, 89, 95),
    (11, 95, 106),
    (12, 106, 110),
    (13, 110, 117),
    (14, 117, 120),
    (15, 120, 126),
]


class ServiceRow(TypedDict):
    service: str
    price: int


def save_categories() -> None:
    """Создаёт все строки :class:`Category` из :data:`CATEGORIES`."""
    Category.objects.bulk_create(
        [Category(title=title) for title in CATEGORIES],
        ignore_conflicts=True,
    )


def load_services(services_json_path: Path | str = Path('price/services.json')) -> list[ServiceRow]:
    """Читает необработанные строки услуг, выгруженные из прайс-листа."""
    with open(services_json_path, 'r', encoding='utf-8') as f:
        return json.load(f)['data']


def save_services(rows: list[ServiceRow]) -> None:
    """Создаёт строки :class:`Service`, распределяя каждую по категории согласно диапазону."""
    categories_by_title = {category.title: category for category in Category.objects.all()}
    services = []
    for category_index, start, end in CATEGORY_RANGES:
        category = categories_by_title[CATEGORIES[category_index]]
        for row in rows[start:end]:
            services.append(Service(
                service_name=row['service'],
                service_price=str(row['price']),
                category=category,
            ))
    Service.objects.bulk_create(services)


def main() -> None:
    save_categories()
    save_services(load_services())


if __name__ == '__main__':
    main()
