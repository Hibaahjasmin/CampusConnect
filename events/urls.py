
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('api/events/', views.event_list, name='event_list'),
    path('api/events/create/', views.create_event),
    path('api/events/<int:id>/update/', views.update_event),
    ]
