from typing import Any

from django.contrib import messages
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.views.generic import ListView
from django.views.generic.edit import FormMixin

from for_patients.forms import QuestionForm
from for_patients.models import Questions, WorkExamples


class WorkExamplesView(ListView):
    """Постраничная галерея примеров лечения «до/после»."""

    template_name = 'for_patients/work_examples.html'
    context_object_name = 'work_examples'
    allow_empty = False
    paginate_by = 6

    def get_queryset(self) -> QuerySet[WorkExamples]:
        return WorkExamples.objects.filter(is_shown=True).order_by('-id')

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Примеры работ'
        return context


class QuestionsView(ListView, FormMixin):
    """Список опубликованных вопросов-ответов и форма для отправки нового вопроса."""

    template_name = 'for_patients/questions.html'
    context_object_name = 'questions'
    paginate_by = 10
    form_class = QuestionForm

    def get_success_url(self) -> str:
        return self.request.path

    def get_queryset(self) -> QuerySet[Questions]:
        return Questions.objects.filter(~Q(answer_text=''), Q(is_shown=True))

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        form = self.get_form()
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваш вопрос принят в обработку')
            return self.form_valid(form)
        messages.error(request, 'Произошла ошибка')
        return HttpResponseRedirect(self.get_success_url())

    def get_context_data(self, *, object_list: Any = None, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ответы на вопросы'
        return context
