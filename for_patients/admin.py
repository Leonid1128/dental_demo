from django.contrib import admin
from django.utils.safestring import mark_safe
from tinymce.widgets import TinyMCE

from for_patients.models import Questions, WorkExamples


class WorkExamplesAdmin(admin.ModelAdmin):
    list_display = ('description_before', 'description_after', 'get_before', 'get_after', 'is_shown')
    list_display_links = ('description_before', 'description_after', 'get_before', 'get_after', 'is_shown')
    readonly_fields = ('get_before', 'get_after',)

    def get_before(self, obj):
        return mark_safe(f'<img src={obj.before.url} width="30%" height="inherit">')

    def get_after(self, obj):
        return mark_safe(f'<img src={obj.after.url} width="30%" height="inherit">')

    get_before.short_description = "Фото до"
    get_after.short_description = "Фото после"


class QuestionsAdmin(admin.ModelAdmin):
    list_filter = ('question_time',)
    search_fields = ('question_text',)


admin.site.register(Questions, QuestionsAdmin)
admin.site.register(WorkExamples, WorkExamplesAdmin)
