from django.db import models


class WorkExamples(models.Model):
    """Пара фото «до/после», демонстрирующая завершённое лечение."""

    before = models.ImageField(upload_to='for_patients/before/', verbose_name='Фото до')
    after = models.ImageField(upload_to='for_patients/after/', verbose_name='Фото после')
    description_before = models.CharField(max_length=255, verbose_name='Описание работы До', default='', blank=True)
    description_after = models.CharField(max_length=255, verbose_name='Описание работы После', default='', blank=True)
    description = models.TextField(verbose_name='Описание работы (в прямоугольнике)', blank=True)
    is_shown = models.BooleanField(default=True, verbose_name="Отображать на странице примеров")

    class Meta:
        verbose_name = "Примеры работ"
        verbose_name_plural = "Примеры работ"

    def __str__(self) -> str:
        return self.description_before or f'Пример работ #{self.pk}'


class Questions(models.Model):
    """Вопрос пациента, опционально отвеченный и опубликованный персоналом."""

    user_email = models.EmailField(default='', verbose_name='Почта пользователя')
    question_text = models.TextField(verbose_name='Вопрос')
    answer_text = models.TextField(null=True, verbose_name='Ответ')
    question_time = models.DateTimeField(auto_now=True, verbose_name="Дата вопроса")
    is_shown = models.BooleanField(default=False, verbose_name='Показывать на странице "Ответы на вопросы"')
    moderation = models.BooleanField(default=False, verbose_name='Проверено администратором')

    class Meta:
        verbose_name = "Вопросы"
        verbose_name_plural = "Вопросы"
        ordering = ['-question_time']

    def __str__(self) -> str:
        return f'{self.question_text}\n{self.answer_text}'

    @property
    def is_answered(self) -> bool:
        """Дал ли персонал ответ на этот вопрос."""
        return bool(self.answer_text)
