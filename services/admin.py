from django.contrib import admin
from django.db import models
from django.utils.safestring import mark_safe
from tinymce.widgets import TinyMCE

from services.models import Event


class EventsAdmin(admin.ModelAdmin):
    list_display = ('title', 'create_time', 'get_photo',)
    list_display_links = ('title', 'create_time',)
    search_fields = ('title',)
    readonly_fields = ('get_photo',)
    exclude = ['create_time']
    formfield_overrides = {
        models.TextField: {'widget': TinyMCE()}
    }

    def get_photo(self, obj):
        return mark_safe(f'<img src={obj.photo.url} width="50%" height="auto">')

    get_photo.short_description = "Фото"


admin.site.register(Event, EventsAdmin)
