from django.test import TestCase
from django.urls import reverse

from about.test_utils import make_test_image

from .models import Questions, WorkExamples


class WorkExamplesModelTests(TestCase):
    def test_str_falls_back_to_pk_without_description(self) -> None:
        example = WorkExamples.objects.create(before=make_test_image(), after=make_test_image())
        self.assertEqual(str(example), f'Пример работ #{example.pk}')

    def test_str_uses_description_before_when_present(self) -> None:
        example = WorkExamples.objects.create(
            before=make_test_image(), after=make_test_image(), description_before='Отбеливание',
        )
        self.assertEqual(str(example), 'Отбеливание')


class QuestionsModelTests(TestCase):
    def test_is_answered_false_without_answer(self) -> None:
        question = Questions.objects.create(user_email='a@example.com', question_text='?', answer_text=None)
        self.assertFalse(question.is_answered)

    def test_is_answered_true_with_answer(self) -> None:
        question = Questions.objects.create(user_email='a@example.com', question_text='?', answer_text='Ответ')
        self.assertTrue(question.is_answered)


class WorkExamplesViewTests(TestCase):
    def test_hides_examples_marked_not_shown(self) -> None:
        WorkExamples.objects.create(before=make_test_image(), after=make_test_image(), is_shown=True)
        WorkExamples.objects.create(before=make_test_image(), after=make_test_image(), is_shown=False)
        response = self.client.get(reverse('for_patients:work_examples'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['work_examples']), 1)

    def test_returns_404_when_no_examples_exist(self) -> None:
        response = self.client.get(reverse('for_patients:work_examples'))
        self.assertEqual(response.status_code, 404)


class QuestionsViewTests(TestCase):
    def test_only_answered_and_shown_questions_are_listed(self) -> None:
        Questions.objects.create(user_email='a@example.com', question_text='shown', answer_text='ok', is_shown=True)
        Questions.objects.create(user_email='b@example.com', question_text='hidden', answer_text='ok', is_shown=False)
        Questions.objects.create(user_email='c@example.com', question_text='unanswered', answer_text='', is_shown=True)
        response = self.client.get(reverse('for_patients:questions_and_answers'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['questions']), 1)

    def test_valid_post_creates_question_and_redirects(self) -> None:
        response = self.client.post(reverse('for_patients:questions_and_answers'), data={
            'user_email': 'patient@example.com',
            'question_text': 'Больно ли ставить пломбу?',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Questions.objects.filter(user_email='patient@example.com').exists())

    def test_invalid_post_does_not_create_question(self) -> None:
        response = self.client.post(reverse('for_patients:questions_and_answers'), data={
            'user_email': 'not-an-email',
            'question_text': '',
        })
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Questions.objects.exists())
