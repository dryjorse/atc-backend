# admin.py
from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin
from .models import Tour, TourImage

class TourImageInline(admin.TabularInline):
    model = TourImage
    extra = 3  # сколько пустых полей показывать

@admin.register(Tour)
class TourAdmin(TabbedTranslationAdmin):
    inlines = [TourImageInline]