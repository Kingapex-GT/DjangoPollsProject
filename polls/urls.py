from django.urls import path
from polls import views

urlpatterns = [
    # ... your other urls ...
    path('survey/<int:question_id>/', views.survey_view, name='survey_view'),
]