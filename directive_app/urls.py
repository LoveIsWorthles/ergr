from django.urls import path
from . import views

urlpatterns = [
    # This maps the empty route to your view function
    path('', views.directive_home, name='directive_home'),
]