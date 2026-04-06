from django.db import models

class ContactInfo(models.Model):
    phone = models.CharField(max_length=50, blank=True, verbose_name='Телефон')
    email = models.EmailField(blank=True, verbose_name='Email')
    wk = models.CharField(max_length=100, blank=True, verbose_name='WK')
    facebook = models.CharField(max_length=100, blank=True, verbose_name='Facebook')
    whatsapp = models.CharField(max_length=50, blank=True, verbose_name='WhatsApp')
    instagram = models.CharField(max_length=100, blank=True, verbose_name='Instagram')

    class Meta:
        verbose_name = 'Контактная информация'
        verbose_name_plural = 'Контактная информация'

    def __str__(self):
        return 'Контактная информация'

    def save(self, *args, **kwargs):
        self.pk = 1  
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
    
class Content(models.Model):
    title = models.CharField(max_length=200, blank=True, verbose_name='Заголовок')
    banner_image = models.ImageField(upload_to='site_content/', blank=True, verbose_name='Картинка баннера')
    places_description = models.TextField( blank=True, verbose_name='Описание мест')
    form_image = models.ImageField(upload_to='site_content/', blank=True, verbose_name='Картинка формы')

    class Meta:
        verbose_name = 'Контент'
        verbose_name_plural = 'Контент'

    def __str__(self):
        return 'Контент'

    def save(self, *args, **kwargs):
        self.pk = 1  
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

class AboutUs(models.Model):
    description = models.TextField(blank=True, verbose_name='Описание')

    class Meta:
        verbose_name = 'О нас'
        verbose_name_plural = 'О нас'

    def __str__(self):
        return 'О нас'

    def save(self, *args, **kwargs):
        self.pk = 1  
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
    
class Video(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название видео')
    url = models.URLField(verbose_name='Ссылка на YouTube видео')

    class Meta:
        verbose_name = 'Видео'
        verbose_name_plural = 'Видео'

    def __str__(self):
        return 'Видео'
