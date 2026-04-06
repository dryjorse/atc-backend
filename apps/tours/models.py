from django.db import models
from common.validators import image_validator
from django.core.validators import MinValueValidator, MaxValueValidator
from .constants import MIN_DURATION_DAYS, MAX_DURATION_DAYS, Season
from common.constants import Region

class Tour(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название", db_index=True)
    description = models.TextField( verbose_name="Описание")
    main_image = models.ImageField(upload_to='tours/', validators=[image_validator],  verbose_name="Главное изображение")
    duration = models.IntegerField(
        verbose_name='Продолжительность (дней)',
        validators=[MinValueValidator(MIN_DURATION_DAYS), MaxValueValidator(MAX_DURATION_DAYS)]
    )
    season_start = models.IntegerField(
        choices=Season.choices,
        verbose_name='Начало сезона'
    )
    season_end = models.IntegerField(
        choices=Season.choices,
        verbose_name='Конец сезона'
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена", validators=[MinValueValidator(0)])
    region = models.CharField(max_length=20, choices=Region.choices, verbose_name="Регион")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    rating = models.PositiveIntegerField(default=0, verbose_name='Популярность')

    class Meta:
        verbose_name = 'Тур'
        verbose_name_plural = 'Туры'
        ordering = ['rating']  

    def __str__(self):
        return self.name

class TourImage(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='tours/', validators=[image_validator], verbose_name="Изображение")

    def __str__(self):
        return f'Фото для {self.tour.name}'