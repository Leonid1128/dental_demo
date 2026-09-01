from django.db import models


class Review(models.Model):
    """Отзыв, отправленный пациентом, отображаемый на странице отзывов и/или главной."""

    username = models.CharField(max_length=50, verbose_name='Имя пользователя')
    review_text = models.TextField(verbose_name='Отзыв')
    star = models.IntegerField(default=0, verbose_name='Рейтинг')
    time_create = models.DateTimeField(auto_now=True, verbose_name="Дата отзыва")
    is_shown = models.BooleanField(default=False, verbose_name="Показывать на странице отзывов")
    is_on_main = models.BooleanField(default=False, verbose_name="Показывать на главной")
    moderation = models.BooleanField(default=False, verbose_name='Проверено администратором')

    class Meta:
        verbose_name = "Отзывы"
        verbose_name_plural = "Отзывы"

    def __str__(self) -> str:
        return f'{self.username}: {self.review_text}'
