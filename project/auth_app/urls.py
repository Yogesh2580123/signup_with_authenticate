from django.urls import path
from .views import RegisterAPIView, LoginAPIView, LogoutView, Dashoboardview
from rest_framework_simplejwt.views import token_obtain_pair, token_refresh

urlpatterns = [
    path('user/', RegisterAPIView.as_view(), name="user"),
    path('login/', LoginAPIView.as_view(), name="login"),
    path('logout/', LogoutView.as_view(), name="logout"),
    path('dash/', Dashoboardview.as_view(), name="dash"),
    path('user/', RegisterAPIView.as_view(), name="user"),
    path("token/", token_obtain_pair, name="token"),
    path("refresh/", token_refresh, name="refresh"),
]
