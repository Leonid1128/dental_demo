import os.path

from django.db import models
from django.urls import reverse
from slugify import slugify


class Gallery(models.Model):
    """Именованная фотогалерея, отображаемая в разделе «о нас»."""

    title = models.CharField(max_length=255, verbose_name='Название галереи')
    gallery_slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='Ссылка галлереи')

    class Meta:
        verbose_name = "Галереи"
        verbose_name_plural = "Галереи"

    def __str__(self) -> str:
        return f'{self.title}'

    def get_absolute_url(self) -> str:
        return reverse('about:gallery_detail', kwargs={'gallery_slug': self.gallery_slug})


def user_directory_path(instance: "GalleryImages", filename: str) -> str:
    """Формирует путь загрузки для фото галереи, разделённый по названию галереи."""
    return 'gallery/{0}/{1}'.format(slugify(instance.gallery.title), filename)


class GalleryImages(models.Model):
    """Одно фото, принадлежащее галерее :class:`Gallery`."""

    gallery = models.ForeignKey(Gallery, related_name="gallery_photos", on_delete=models.CASCADE,
                                verbose_name='Галерея')
    image = models.ImageField(upload_to=user_directory_path, verbose_name='Фото для галереи')

    class Meta:
        verbose_name = "Фото для галереи"
        verbose_name_plural = "Фото для галереи"

    def __str__(self) -> str:
        return f'{self.gallery}'


class OurDocuments(models.Model):
    """Скан сертификата/лицензии, отображаемый на сайте."""

    image = models.ImageField(upload_to='our_documents/', verbose_name='Фото или скан документа')

    class Meta:
        verbose_name = "Сертификаты"
        verbose_name_plural = "Сертификаты"

    def __str__(self) -> str:
        return f'{self.image}'


class OurFilesDocuments(models.Model):
    """Загружаемый файл документа (например, PDF), отображаемый на сайте."""

    file = models.FileField(upload_to='our_documents/documents/', verbose_name='Файл документа')

    class Meta:
        verbose_name = "Документы"
        verbose_name_plural = "Документы"

    def __str__(self) -> str:
        return self.filename()

    def filename(self) -> str:
        return os.path.basename(self.file.name)


class Vacancies(models.Model):
    """Открытая вакансия, опубликованная на странице «вакансии»."""

    title = models.CharField(max_length=255, verbose_name='Название вакансии')
    description = models.TextField(verbose_name='Описание вакансии')
    requirements = models.TextField(verbose_name='Требования')

    class Meta:
        verbose_name = "Вакансии"
        verbose_name_plural = "Вакансии"

    def __str__(self) -> str:
        return f'{self.title}'


class Videos(models.Model):
    """Одно видео (внешняя ссылка), отображаемое в видеогалерее."""

    video = models.URLField(verbose_name='Ссылка')

    class Meta:
        verbose_name = "Видео"
        verbose_name_plural = "Видео"

    def __str__(self) -> str:
        return self.video
