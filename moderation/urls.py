from django.urls import path

from .views import AnswersAdministrate, ReviewsAdministrate, SpecialistReviewsAdministrate

app_name = 'moderation'

urlpatterns = [
    path('moderation_answers/', AnswersAdministrate.as_view(), name='moderation_answers'),
    path('moderation_reviews/', ReviewsAdministrate.as_view(), name='moderation_reviews'),
    path('moderation_specialist_reviews/', SpecialistReviewsAdministrate.as_view(),
        name='moderation_specialist_reviews'),
]
