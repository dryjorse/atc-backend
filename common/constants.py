from django.db import models  

class Region(models.TextChoices):
    Bishkek = 'bishkek', 'Бишкек'
    Chuy = 'chuy', 'Чуй'
    Talas = 'talas', 'Талас'
    Issyk_kul = 'issyk_kul', 'Иссык-куль'
    Naryn = 'naryn', 'Нарын'
    Jalal_abad = 'jalal_abad', 'Джалал-Абад'
    Osh = 'osh', 'Ош'
    Batken = 'batken', 'Баткен'