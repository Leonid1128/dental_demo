from typing import Any

from django.views.generic import DetailView, ListView, TemplateView

from .models import Gallery, OurDocuments, OurFilesDocuments, Vacancies, Videos


class GalleryList(ListView):
    """Список всех фотогалерей."""

    model = Gallery
    template_name = 'about/photogallery_list.html'
    context_object_name = 'gallery'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Галерея'
        return context


class GalleryDetail(DetailView):
    """Одна фотогалерея со всеми её изображениями."""

    model = Gallery
    context_object_name = 'gallery'
    template_name = 'about/photogallery_detail.html'
    slug_field = 'gallery_slug'
    slug_url_kwarg = 'gallery_slug'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = str(context['gallery'].title)
        return context


class VacanciesList(ListView):
    """Список открытых вакансий."""

    model = Vacancies
    template_name = 'about/vacancies.html'
    context_object_name = 'vacancies'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Вакансии'
        return context


class OurDocumentsList(ListView):
    """Список сканов сертификатов и загружаемых документов."""

    model = OurDocuments
    template_name = 'about/our_documents.html'
    context_object_name = 'documents'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['docs'] = OurFilesDocuments.objects.all()
        context['title'] = 'Наши документы'
        return context


class ContactsView(TemplateView):
    """Статическая страница контактов."""

    template_name = 'about/contacts.html'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Контакты'
        return context


class AboutUsView(TemplateView):
    """Статическая страница «о нас»."""

    template_name = 'about/about_us.html'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'О нас'
        return context


class ForPartnersView(TemplateView):
    """Статическая страница, адресованная потенциальным партнёрам."""

    template_name = 'about/for_partners.html'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Партнёрам'
        return context


class VideoView(ListView):
    """Список опубликованных видео."""

    template_name = 'about/videogallery.html'
    model = Videos
    context_object_name = 'videos'

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Видеогалерея'
        return context
