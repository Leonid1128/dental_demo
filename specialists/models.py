from django.db import models
from django.urls import reverse


class Specialist(models.Model):
    """Сотрудник клиники с публичной страницей профиля."""

    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    patronymic = models.CharField(max_length=100, verbose_name='Отчество')
    description = models.TextField(verbose_name='Краткая информация о специалисте', default='', blank=True)
    photo = models.ImageField(upload_to='specialists/specialists_photos/', verbose_name="Фото специалиста")
    specialization = models.CharField(max_length=100, verbose_name='Специализация')
    diplomas = models.TextField(verbose_name='Дипломы')
    vk = models.CharField(max_length=255, default='', blank=True, verbose_name='Ссылка на вк (опционально)')
    tg = models.CharField(max_length=255, default='', blank=True, verbose_name='Ссылка на телеграм (опционально)')
    mail = models.EmailField(default='', blank=True, verbose_name='Электронная почта специалиста (опционально)')
    is_on_main = models.BooleanField(default=False, verbose_name="Показывать на главной странице")
    specialist_slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='Ссылка специалиста')

    def __str__(self) -> str:
        return f'{self.last_name} {self.first_name} {self.patronymic}'

    def get_absolute_url(self):
        return reverse('specialists:specialist_detail', kwargs={'specialist_slug': self.specialist_slug})

    class Meta:
        verbose_name = "Специалисты"
        verbose_name_plural = "Специалисты"


class Certificates(models.Model):
    """Изображение сертификата, принадлежащее специалисту :class:`Specialist`."""

    image = models.ImageField(upload_to='specialists/certificates_photos/', verbose_name='Сертификат')
    specialist = models.ForeignKey(Specialist, related_name="certificates", on_delete=models.CASCADE,
                                   verbose_name='Специалист')

    def __str__(self) -> str:
        return f'{self.specialist.first_name} {self.specialist.last_name} {self.specialist.patronymic}'

    class Meta:
        verbose_name = "Сертификаты"
        verbose_name_plural = "Сертификаты"


class Reviews(models.Model):
    """Отзыв пациента, оставленный о конкретном специалисте :class:`Specialist`."""

    username = models.CharField(max_length=50, verbose_name='Имя пользователя')
    review_text = models.TextField(verbose_name='Отзыв')
    time_create = models.DateTimeField(auto_now=True, verbose_name="Дата отзыва")
    is_shown = models.BooleanField(default=False, verbose_name="Показывать на странице специалиста")
    moderation = models.BooleanField(default=False, verbose_name='Проверено администратором')
    specialist = models.ForeignKey(Specialist, related_name="reviews", on_delete=models.CASCADE,
                                   verbose_name='Специалист')

    def __str__(self) -> str:
        return f'{self.specialist.first_name} {self.specialist.last_name} {self.review_text}'

    class Meta:
        verbose_name = "Отзывы Специалистов"
        verbose_name_plural = "Отзывы специалистов"
