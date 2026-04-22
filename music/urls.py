from django.urls import path
from . import views

app_name = 'music'

urlpatterns = [
    # Album 
    path('', views.AlbumListView.as_view(), name='album_list'),
    path('albums/', views.AlbumListView.as_view(), name='album_list'),
    path('albums/ajouter/', views.AlbumCreateView.as_view(), name='album_add'),
    path('albums/<int:pk>/', views.AlbumDetailView.as_view(), name='album_detail'),
    path('albums/modifier/<int:pk>/', views.AlbumUpdateView.as_view(), name='album_edit'),
    path('albums/supprimer/<int:pk>/', views.AlbumDeleteView.as_view(), name='album_delete'),

    # Song 
    path('songs/', views.SongListView.as_view(), name='song_list'),
    path('songs/ajouter/', views.SongCreateView.as_view(), name='song_add'),
    path('songs/<int:pk>/', views.SongDetailView.as_view(), name='song_detail'),
    path('songs/<int:pk>/modifier/', views.SongUpdateView.as_view(), name='song_edit'),
    path('songs/<int:pk>/supprimer/', views.SongDeleteView.as_view(), name='song_delete'),
    path('songs/<int:pk>/ajouter-playlist/', views.SongAddToPlaylistView, name='song_add_to_playlist'),

    # Playlist 
    path('playlists/', views.PlaylistListView.as_view(), name='playlist_list'),
    path('playlists/ajouter/', views.PlaylistCreateView.as_view(), name='playlist_add'),
    path('playlists/<int:pk>/', views.PlaylistDetailView.as_view(), name='playlist_detail'),
    path('playlists/<int:pk>/modifier/', views.PlaylistUpdateView.as_view(), name='playlist_edit'),
    path('playlists/<int:pk>/supprimer/', views.PlaylistDeleteView.as_view(), name='playlist_delete'),
    path('playlists/<int:pk>/ajouter-songs/', views.PlaylistAddSongView.as_view(), name='playlist_add_song'),
]