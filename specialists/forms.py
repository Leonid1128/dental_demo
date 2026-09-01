from typing import Any

from crispy_forms.helper import FormHelper
from django import forms

from .models import Reviews


class AddReview(forms.ModelForm):
    """Форма, используемая посетителями для отзыва о конкретном специалисте."""

    class Meta:
        model = Reviews
        fields = ('username', 'review_text')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control mb-3', 'placeholder': 'Ваше имя'}),
            'review_text': forms.Textarea(
                attrs={'class': 'form-control', 'placeholder': 'Отзыв', 'aria-label': 'With textarea',
                       'maxlength': 200}),
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.form_show_labels = False
