from django.urls import path
from . import views

app_name = 'media_control'

urlpatterns = [
    path('', views.media_home, name='media_home'),
    path('media/', views.MediaItemListView.as_view(), name='media_list'),
    path('media/<int:pk>/', views.MediaItemDetailView.as_view(), name='media_detail'),
    path('playlists/', views.PlaylistListView.as_view(), name='playlist_list'),
    path('playlists/<int:pk>/', views.PlaylistDetailView.as_view(), name='playlist_detail'),
    path('playlists/new/', views.PlaylistCreateView.as_view(), name='playlist_create'),
    path('playlists/<int:pk>/edit/', views.PlaylistUpdateView.as_view(), name='playlist_edit'),
    path('media/<int:media_id>/add-to-playlist/<int:playlist_id>/', views.add_to_playlist, name='add_to_playlist'),
    path('playlists/<int:playlist_id>/remove/<int:item_id>/', views.remove_from_playlist, name='remove_from_playlist'),
    path('media/<int:media_id>/play/', views.start_playback, name='start_playback'),
    path('media/<int:media_id>/play/<int:playlist_id>/', views.start_playback, name='start_playback_from_playlist'),
    path('playback/<int:history_id>/end/', views.end_playback, name='end_playback'),
] 