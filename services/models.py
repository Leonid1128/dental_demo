from django.db import models


class Event(models.Model):
    """Новость/мероприятие учебного центра, новые отображаются первыми."""

    title = models.CharField(max_length=255, verbose_name='Заголовок мероприятия')
    description = models.TextField(verbose_name='Описание мероприятия')
    create_time = models.DateField(auto_now=True, verbose_name="Дата")
    photo = models.ImageField(upload_to='service/events/', verbose_name="Фото мероприятия")

    class Meta:
        verbose_name = "Мероприятие"
        verbose_name_plural = "Мероприятия"
        ordering = ['-create_time', '-id']

    def __str__(self) -> str:
        return f'{self.title} {self.description}'
