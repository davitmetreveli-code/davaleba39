from django.urls import path
from .views import ProductListAPIView, ReviewListAPIView

urlpatterns = [
    path('products/', ProductListAPIView.as_view()),
    path('reviews/', ReviewListAPIView.as_view()),
]