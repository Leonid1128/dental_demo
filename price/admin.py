from django.contrib import admin
from .models import Service, Category


class ServiceAdmin(admin.ModelAdmin):
    sortable_by = ('service_name', 'category',)
    search_fields =('service_name', 'service_price',)
    list_display = ('service_name', 'service_price', 'category',)


admin.site.register(Service, ServiceAdmin)


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)


admin.site.register(Category, CategoryAdmin)
