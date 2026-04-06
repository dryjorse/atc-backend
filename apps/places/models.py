from django.db import models
from common.constants import Region
from common.validators import image_validator

class Place(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name="Название")
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    main_image = models.ImageField(upload_to='places/', blank=True, verbose_name="Главное изображение")
    region = models.CharField(max_length=20, choices=Region.choices, verbose_name="Регион")

    class Meta:
        verbose_name = 'Место'
        verbose_name_plural = 'Места'
    
    def __str__(self):
        return self.name
    
class PlaceImage(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='places/', validators=[image_validator], verbose_name="Изображение")

    def __str__(self):
        return f'Фото для {self.place.name}'