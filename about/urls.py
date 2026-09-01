from django.urls import path

from .views import (
    AboutUsView,
    ContactsView,
    ForPartnersView,
    GalleryDetail,
    GalleryList,
    OurDocumentsList,
    VacanciesList,
    VideoView,
)

app_name = 'about'

urlpatterns = [
    path('gallery/', GalleryList.as_view(), name='gallery_list'),
    path('gallery/<slug:gallery_slug>/', GalleryDetail.as_view(), name='gallery_detail'),
    path('vacancies/', VacanciesList.as_view(), name='vacancies'),
    path('our_documents/', OurDocumentsList.as_view(), name='our_documents'),
    path('for_partners/', ForPartnersView.as_view(), name='for_partners'),
    path('', ContactsView.as_view(), name='contacts'),
    path('about_us/', AboutUsView.as_view(), name='about_us'),
    path('videogallery/', VideoView.as_view(), name='videogallery'),
]
