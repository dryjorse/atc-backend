from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect
from .models import ContactInfo

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not ContactInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def get_urls(self):
        urls = super().get_urls()
        custom = [
            path('', self.admin_site.admin_view(self.redirect_to_edit))
        ]
        return custom + urls

    def redirect_to_edit(self, request):
        obj = ContactInfo.get()
        return redirect(f'/admin/site_content/contactinfo/{obj.pk}/change/')