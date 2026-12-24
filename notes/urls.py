from django.urls import path
from .views import NoteList, NoteDetail


urlpatterns = [

    path(
        'notes/',
        NoteList.as_view(),
        name='note-list'
    ),

    path(
        'notes/<uuid:pk>/',
        NoteDetail.as_view(),
        name='note-detail'
    ),

]