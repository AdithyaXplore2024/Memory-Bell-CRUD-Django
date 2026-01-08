from django.urls import path
# this imports all the views from the views.py
from . import views

urlpatterns = [
    # this is the home url
    path('', views.home, name='home'),
    # this is the single memory url
    path('memory-detail/<str:id>/', views.memory_detail, name='memory-detail'),
    # this is the add memory url
    path('add-memory/', views.add_memory, name='add-memory'),
    # this is the edit memory url
    path('edit-memory/<str:id>/', views.edit_memory, name='edit-memory'),
    # this is the delete memory url
    path('delete-memory/<str:id>/', views.delete_memory, name='delete-memory'),
]
