from django.urls import path
from .views import LoginView,RegisterView,ProfileView,LogoutView,RefreshView

urlpatterns=[
    path("register/",RegisterView.as_view()),
    path("login/",LoginView.as_view()),
    path("profile/",ProfileView.as_view()),
    path("refresh/",RefreshView.as_view()),
    path("auth/logout/",LogoutView.as_view()),
    path("auth/refresh/",RefreshView.as_view()),
]