from django.urls import path

from .views import (
    orthodontics_view,
    orthopedics_view,
    prevention_view,
    surgery_view,
    therapy_view,
    training_center_view,
)

app_name = 'services'

urlpatterns = [
    path('orthodontics/', orthodontics_view, name='orthodontics'),
    path('therapy/', therapy_view, name='therapy'),
    path('surgery/', surgery_view, name='surgery'),
    path('orthopedics/', orthopedics_view, name='orthopedics'),
    path('prevention/', prevention_view, name='prevention'),
    path('training_center/', training_center_view, name='training'),
]
