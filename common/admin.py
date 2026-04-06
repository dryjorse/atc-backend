from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect

class SingletonModelAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def get_urls(self):
        urls = super().get_urls()
        info = self.model._meta
        custom = [
            path('', self.admin_site.admin_view(self.redirect_to_edit))
        ]
        return custom + urls

    def redirect_to_edit(self, request):
        obj = self.model.get()
        info = self.model._meta
        return redirect(f'/admin/{info.app_label}/{info.model_name}/{obj.pk}/change/')