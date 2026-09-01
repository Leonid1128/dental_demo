"""Настройки, используемые при запуске набора тестов.

Не даёт файлам, загружаемым в ходе тестов (тестовые данные ImageField/
FileField), попадать в реальный MEDIA_ROOT — они перенаправляются во
временную директорию, которую можно безопасно удалить. Запуск тестов:

    python manage.py test --settings=dentaldemo.settings_test
"""
import tempfile

from .settings import *  # noqa: F401,F403

MEDIA_ROOT = tempfile.mkdtemp(prefix='dentaldemo-test-media-')

PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']  # ускоряет тесты; никогда не использовать в проде
