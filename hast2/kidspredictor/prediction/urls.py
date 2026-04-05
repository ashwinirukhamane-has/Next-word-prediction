from django.urls import path
from . import views

urlpatterns = [
    path('predict/', views.predict_next_words, name='predict_next'),
]
