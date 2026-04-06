from django.db import models

MIN_DURATION_DAYS = 1
MAX_DURATION_DAYS = 6
    
class Season(models.IntegerChoices):
    JANUARY = 1, 'Январь'
    FEBRUARY = 2, 'Февраль'
    MARCH = 3, 'Март'
    APRIL = 4, 'Апрель'
    MAY = 5, 'Май'
    JUNE = 6, 'Июнь'
    JULY = 7, 'Июль'
    AUGUST = 8, 'Август'
    SEPTEMBER = 9, 'Сентябрь'
    OCTOBER = 10, 'Октябрь'
    NOVEMBER = 11, 'Ноябрь'
    DECEMBER = 12, 'Декабрь'