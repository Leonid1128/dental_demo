from django.db import models


class Category(models.Model):
    """Группировка услуг в прайс-листе (например, «Терапия», «Хирургия»)."""

    title = models.CharField(max_length=255, unique=True, verbose_name='Название')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self) -> str:
        return self.title


class Service(models.Model):
    """Одна услуга с ценой, принадлежащая категории :class:`Category`."""

    service_name = models.CharField(max_length=255, verbose_name='Название услуги')
    service_price = models.CharField(max_length=255, verbose_name="Стоимость")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='services',
                                 verbose_name='Категория')

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        ordering = ['pk']

    def __str__(self) -> str:
        return self.service_name
