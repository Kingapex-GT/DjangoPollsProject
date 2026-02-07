from django.contrib import admin
from django.urls import path, include
from polls import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('polls/', include('polls.urls')),
    # This is the line that fixes your 404 error:
    path('survey/<int:question_id>/', views.survey_view, name='survey_view'),
]
from django.views.generic import RedirectView # Add this import at the top

urlpatterns = [
    path('admin/', admin.site.urls),
    path('polls/', include('polls.urls')),
    path('survey/<int:question_id>/', views.survey_view, name='survey_view'),
    
    # ADD THIS LINE: It sends the "empty" home page to your first question
    path('', RedirectView.as_view(url='survey/2/')), 
]