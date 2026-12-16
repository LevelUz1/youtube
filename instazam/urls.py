
from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Video
    path('video/', views.video_list, name='videos'),
    path('video/create/', views.create_video, name='create_video'),

    # Music
    path('music/', views.music_list, name='music'),
    path('music/create/', views.create_music, name='create_music'),

    # Photo
    path('photo/', views.photo_list, name='photos'),
    path('photo/create/', views.create_photo, name='create_photo'),

    # File
    path('file/', views.file_list, name='files'),
    path('file/create/', views.create_file, name='create_file'),
]
