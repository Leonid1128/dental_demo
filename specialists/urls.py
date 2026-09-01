from django.urls import path

from .views import SpecialistDetail, SpecialistList

app_name = 'specialists'

urlpatterns = [
    path('', SpecialistList.as_view(), name='specialist_list'),
    path('<slug:specialist_slug>/', SpecialistDetail.as_view(), name='specialist_detail'),
]
