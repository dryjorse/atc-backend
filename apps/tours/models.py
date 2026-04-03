from django.db import models
from common.validators import image_validator

class Tour(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    main_image = models.ImageField(upload_to='tours/', validators=[image_validator])

    def __str__(self):
        return self.name

class TourImage(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='tours/', validators=[image_validator])

    def __str__(self):
        return f'Фото для {self.tour.name}'