from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:id>/', views.edit_note, name='edit_note'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'),
    path('favourite/<int:id>/', views.favourite_note, name='favourite_note'),
    path('pin/<int:id>/', views.pin_note, name='pin_note'),
    path('archive/<int:id>/', views.archive_note, name='archive_note'),
]