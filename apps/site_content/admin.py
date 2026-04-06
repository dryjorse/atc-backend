from django.contrib import admin
from .models import ContactInfo, Content, AboutUs, Video
from common.admin import SingletonModelAdmin

@admin.register(ContactInfo)
class ContactInfoAdmin(SingletonModelAdmin):
    pass
    
@admin.register(Content)
class ContentAdmin(SingletonModelAdmin):
    pass

@admin.register(AboutUs)
class AboutUsAdmin(SingletonModelAdmin):
    pass

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('name',)