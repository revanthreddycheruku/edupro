from django.urls import path
from . import views

urlpatterns=[
    path('botx', views.botx, name="botx"),
    path('quizx', views.quizx, name="quizx")
]