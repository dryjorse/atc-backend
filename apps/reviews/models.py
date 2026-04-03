from django.db import models
from common.validators import image_validator

class Review(models.Model):
    image = models.ImageField(upload_to='reviews/', validators=[image_validator], verbose_name='Фото отзыва')

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
