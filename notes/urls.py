# notes/urls.py
from django.urls import path
from .views import(
    note_list,
    note_detail,
    note_create,
    note_update,
    note_delete,
)

urlpatterns = [
    # URL pattern for the note list view
    path('', note_list, name='note_list'),

    # URL pattern for the note detail view
    path('note/<int:pk>/', note_detail, name='note_detail'),

    # URL pattern for the note create view
    path('note/new/', note_create, name='note_create'),

    # URL pattern for the note update view
    path('note/<int:pk>/update/', note_update, name='note_update'),

    # URL pattern for the note delete view
    path('note/<int:pk>/delete/', note_delete, name='note_delete'),
]