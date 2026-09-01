from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from for_patients.models import Questions
from reviews.models import Review
from specialists.models import Reviews, Specialist
from about.test_utils import make_test_image

User = get_user_model()


class ModerationAccessControlTests(TestCase):
    """Очереди модерации никогда не должны быть доступны анонимным или не-персоналу пользователям."""

    def setUp(self) -> None:
        self.urls = [
            reverse('moderation:moderation_answers'),
            reverse('moderation:moderation_reviews'),
            reverse('moderation:moderation_specialist_reviews'),
        ]

    def test_anonymous_users_are_forbidden(self) -> None:
        for url in self.urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 403)

    def test_regular_authenticated_users_are_forbidden(self) -> None:
        User.objects.create_user(username='patient', password='pass12345')
        self.client.login(username='patient', password='pass12345')
        for url in self.urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 403)

    def test_superuser_can_access(self) -> None:
        User.objects.create_superuser(username='admin', password='pass12345', email='a@example.com')
        self.client.login(username='admin', password='pass12345')
        for url in self.urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)


class AnswersAdministrateTests(TestCase):
    def setUp(self) -> None:
        User.objects.create_superuser(username='admin', password='pass12345', email='a@example.com')
        self.client.login(username='admin', password='pass12345')

    def test_lists_only_unanswered_unmoderated_questions(self) -> None:
        Questions.objects.create(user_email='a@example.com', question_text='pending', answer_text=None, moderation=False)
        Questions.objects.create(user_email='b@example.com', question_text='done', answer_text='ok', moderation=True)
        response = self.client.get(reverse('moderation:moderation_answers'))
        self.assertEqual(len(response.context['questions']), 1)

    def test_post_saves_answer_and_marks_moderated(self) -> None:
        question = Questions.objects.create(user_email='a@example.com', question_text='?', answer_text=None)
        response = self.client.post(reverse('moderation:moderation_answers'), data={
            'question_pk': question.pk, 'answer_text': 'Ответ администратора', 'is_shown': 'on',
        })
        self.assertEqual(response.status_code, 302)
        question.refresh_from_db()
        self.assertEqual(question.answer_text, 'Ответ администратора')
        self.assertTrue(question.moderation)
        self.assertTrue(question.is_shown)

    def test_post_without_answer_text_is_ignored(self) -> None:
        question = Questions.objects.create(user_email='a@example.com', question_text='?', answer_text=None)
        self.client.post(reverse('moderation:moderation_answers'), data={'question_pk': question.pk, 'answer_text': ''})
        question.refresh_from_db()
        self.assertIsNone(question.answer_text)
        self.assertFalse(question.moderation)


class ReviewsAdministrateTests(TestCase):
    def setUp(self) -> None:
        User.objects.create_superuser(username='admin', password='pass12345', email='a@example.com')
        self.client.login(username='admin', password='pass12345')

    def test_publish_action_marks_review_shown(self) -> None:
        review = Review.objects.create(username='A', review_text='ok', is_shown=False, moderation=False)
        self.client.post(reverse('moderation:moderation_reviews'), data={'action': 'public', 'review_pk': review.pk})
        review.refresh_from_db()
        self.assertTrue(review.is_shown)
        self.assertTrue(review.moderation)

    def test_delete_action_removes_review(self) -> None:
        review = Review.objects.create(username='A', review_text='ok')
        self.client.post(reverse('moderation:moderation_reviews'), data={'action': 'delete', 'review_pk': review.pk})
        self.assertFalse(Review.objects.filter(pk=review.pk).exists())


class SpecialistReviewsAdministrateTests(TestCase):
    def setUp(self) -> None:
        User.objects.create_superuser(username='admin', password='pass12345', email='a@example.com')
        self.client.login(username='admin', password='pass12345')
        self.specialist = Specialist.objects.create(
            first_name='A', last_name='B', patronymic='C', photo=make_test_image(),
            specialization='Терапевт', diplomas='МГМСУ', specialist_slug='a-b',
        )

    def test_publish_action_marks_review_shown(self) -> None:
        review = Reviews.objects.create(username='X', review_text='ok', specialist=self.specialist)
        self.client.post(reverse('moderation:moderation_specialist_reviews'),
                         data={'action': 'public', 'review_pk': review.pk})
        review.refresh_from_db()
        self.assertTrue(review.is_shown)

    def test_delete_action_removes_review(self) -> None:
        review = Reviews.objects.create(username='X', review_text='ok', specialist=self.specialist)
        self.client.post(reverse('moderation:moderation_specialist_reviews'),
                         data={'action': 'delete', 'review_pk': review.pk})
        self.assertFalse(Reviews.objects.filter(pk=review.pk).exists())
