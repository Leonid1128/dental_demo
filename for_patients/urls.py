from django.urls import path

from .views import QuestionsView, WorkExamplesView

app_name = 'for_patients'

urlpatterns = [
    path('work_examples/', WorkExamplesView.as_view(), name='work_examples'),
    path('questions_and_answers/', QuestionsView.as_view(), name='questions_and_answers'),
]
