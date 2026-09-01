from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from dentaldemo import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin_moderation/', include('moderation.urls')),

    path('', include('index.urls')),
    path('services/', include('services.urls')),
    path('price/', include('price.urls')),
    path('specialists/', include('specialists.urls')),
    path('for_patients/', include('for_patients.urls')),
    path('about/', include('about.urls')),
    path('reviews/', include('reviews.urls'))
]

handler404 = "dentaldemo.views.page_not_found_view"

if settings.DEBUG:
    # import debug_toolbar
    # import mimetypes
    #
    # mimetypes.add_type("application/javascript", ".js", True)
    #
    # urlpatterns = [
    #
    #                   path('__debug__/', include(debug_toolbar.urls)),
    #
    #               ] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
