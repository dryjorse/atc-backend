from django.contrib import admin
from django.utils.html import format_html
from modeltranslation.admin import TabbedTranslationAdmin
from .models import Place, PlaceImage

class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 3
    verbose_name = 'Фото'
    verbose_name_plural = 'Фотографии тура'

@admin.register(Place)
class PlaceAdmin(TabbedTranslationAdmin):
    inlines = [PlaceImageInline]
    list_display = ('preview', 'name',)
    list_display_links = ('name',)

    def preview(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" width="60" height="60" style="object-fit: cover; border-radius: 4px;"/>', obj.main_image.url)
        return '—'

    preview.short_description = 'Фото'