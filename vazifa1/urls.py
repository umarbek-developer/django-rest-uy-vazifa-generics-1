from django.urls import path
from . import views


urlpatterns = [
    path('vazifa1/', views.Vazifa1CreateApiView.as_view()),
    path('vazifa1/<int:pk>/', views.Vazifa1DetailApiView.as_view()),

    path('cars/', views.CarListCreateApiView.as_view()),
    path('cars/<int:pk>/', views.CarDetailApiView.as_view()),

    path('telefons/', views.TelefonListCreateApiView.as_view()),
    path('telefons/<int:pk>/', views.TelefonDetailApiView.as_view()),
]

