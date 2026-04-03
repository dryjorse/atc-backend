from django.contrib import admin
from django.utils.html import format_html
from adminsortable2.admin import SortableAdminMixin
from modeltranslation.admin import TabbedTranslationAdmin
from .models import Tour, TourImage

class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 3
    verbose_name = 'Фото'
    verbose_name_plural = 'Фотографии тура'

@admin.register(Tour)
class TourAdmin(SortableAdminMixin, TabbedTranslationAdmin):
    inlines = [TourImageInline]
    list_display = ('preview', 'name', 'price', 'rating')
    list_display_links = ('name',)

    def preview(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" width="60" height="60" style="object-fit: cover; border-radius: 4px;"/>', obj.main_image.url)
        return '—'

    preview.short_description = 'Фото'