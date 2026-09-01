import io

from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image


def make_test_image(name: str = 'test.png', size: tuple[int, int] = (1, 1)) -> SimpleUploadedFile:
    """Возвращает крошечный PNG в памяти, подходящий для тестов ImageField/FileField.

    Позволяет не хранить бинарные тестовые файлы в репозитории.
    """
    buffer = io.BytesIO()
    Image.new('RGB', size, color=(255, 0, 0)).save(buffer, format='PNG')
    buffer.seek(0)
    return SimpleUploadedFile(name, buffer.read(), content_type='image/png')
