from django.contrib import admin
from django.db import models
from django.utils.safestring import mark_safe
from tinymce.widgets import TinyMCE

from .models import Gallery, GalleryImages, OurDocuments, OurFilesDocuments, Vacancies, Videos


class GalleryImagesAdmin(admin.ModelAdmin):
    pass


class GalleryImagesInline(admin.StackedInline):
    model = GalleryImages
    max_num = 15
    extra = 0


class GalleryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'gallery_slug': ('title',)}
    inlines = [GalleryImagesInline, ]


class VacanciesAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'requirements',)
    search_fields = ('title', 'description', 'requirements',)
    formfield_overrides = {
        models.TextField: {'widget': TinyMCE()}
    }


class OurDocumentsAdmin(admin.ModelAdmin):
    list_display = ('get_image',)
    readonly_fields = ('get_image',)

    def get_image(self, obj):
        return mark_safe(f'<img src={obj.image.url} width="20%" height="auto">')

    get_image.short_description = "Документ"


class OurDocsAdmin(admin.ModelAdmin):
    pass


class VideoAdmin(admin.ModelAdmin):
    pass


admin.site.register(OurDocuments, OurDocumentsAdmin)
admin.site.register(OurFilesDocuments, OurDocsAdmin)
admin.site.register(Gallery, GalleryAdmin)
admin.site.register(Vacancies, VacanciesAdmin)
admin.site.register(Videos, VideoAdmin)
