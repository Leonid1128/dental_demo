from typing import Any

from crispy_forms.helper import FormHelper
from django import forms

from .models import Questions

EMAIL_PATTERN = r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,4}$"


class QuestionForm(forms.ModelForm):
    """Форма, используемая пациентами для отправки нового вопроса."""

    class Meta:
        model = Questions
        fields = ('user_email', 'question_text')
        widgets = {
            'user_email': forms.TextInput(attrs={
                'class': 'form-control mb-3',
                'placeholder': 'Ваша почта',
                'id': 'email',
                'pattern': EMAIL_PATTERN,
                'type': 'email',
                'name': 'email',
            }),
            'question_text': forms.Textarea(
                attrs={'class': 'form-control', 'placeholder': 'Ваш вопрос', 'aria-label': 'With textarea'}),
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_show_labels = False
