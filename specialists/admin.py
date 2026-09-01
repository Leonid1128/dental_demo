from django.contrib import admin
from django.db import models
from django.utils.safestring import mark_safe

from .models import Specialist, Certificates, Reviews
from tinymce.widgets import TinyMCE



class CertificatesAdmin(admin.ModelAdmin):
    pass


class CertificatesInline(admin.StackedInline):
    model = Certificates
    max_num = 15
    extra = 0


class SpecialistAdmin(admin.ModelAdmin):
    prepopulated_fields = {'specialist_slug': ('first_name', 'last_name', 'patronymic',)}
    inlines = [CertificatesInline, ]
    list_display = ( 'last_name', 'first_name', 'patronymic', 'get_photo',)
    list_display_links = ('first_name', 'last_name', 'patronymic',)
    search_fields = ('first_name', 'last_name', 'patronymic',)
    readonly_fields = ('get_photo',)
    formfield_overrides = {
        models.TextField: {'widget': TinyMCE()}
    }

    def get_photo(self, obj):
        return mark_safe(f'<img src={obj.photo.url} width="40%" height="auto">')

    get_photo.short_description = "Фото"




class ReviewsAdmin(admin.ModelAdmin):
    list_display = ('username','specialist', 'review_text', 'time_create', 'is_shown',)


admin.site.register(Reviews, ReviewsAdmin)
admin.site.register(Certificates, CertificatesAdmin)
admin.site.register(Specialist, SpecialistAdmin)
