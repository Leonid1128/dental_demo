# Dental Demo

Django-портфолио сайта стоматологической клиники (демо-данные).

## Установка

```bash
python -m venv venv
source venv/bin/activate  
pip install -r requirements.txt
cp .env.example .env      # заполните SECRET_KEY своим значением
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Тесты

Полное покрытие моделей и представлений (views) юнит-тестами Django.
Тесты используют отдельный `settings_test.py`, который направляет
загружаемые в ходе тестов файлы (ImageField/FileField) во временную
директорию, а не в реальный `MEDIA_ROOT`, и ускоряет хеширование паролей.

```bash
python manage.py test --settings=dentaldemo.settings_test
```

## Типизация

Публичные функции и методы (views, forms, models) аннотированы типами
(PEP 484). Для проверки:

```bash
pip install mypy django-stubs
mypy .
```

## Структура

- `about` — галерея, документы, вакансии, видео
- `for_patients` — примеры работ, вопросы и ответы
- `index` — главная страница
- `moderation` — админ-модерация отзывов и вопросов (доступ только для суперпользователей)
- `price` — прайс-лист услуг
- `reviews` — отзывы клиники
- `services` — страницы услуг и учебный центр
- `specialists` — врачи и отзывы о врачах
