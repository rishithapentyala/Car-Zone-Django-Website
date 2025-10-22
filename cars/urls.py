from django.urls import path
from . import views


urlpatterns = [
    path('', views.search, name='cars'),
    path('<int:car_id>/', views.car_details, name='car_details'), 
]
