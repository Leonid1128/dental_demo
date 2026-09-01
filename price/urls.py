from django.urls import path

from .views import price_list

app_name = 'price'

urlpatterns = [
    path('', price_list, name='price'),
]
