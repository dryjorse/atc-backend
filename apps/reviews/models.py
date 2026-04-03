from django.db import models
from common.validators import image_validator

class Review(models.Model):
    image = models.ImageField(upload_to='reviews/', validators=[image_validator])

    