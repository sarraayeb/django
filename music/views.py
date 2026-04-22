from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy 
from django.db.models import Q
from django.shortcuts import redirect, get_object_or_404
from .models import Album, Song, Playlist


# album views
class AlbumListView(ListView):
    model = Album
    template_name = 'music/album_list.html'
    context_object_name = 'albums'
    paginate_by = 10 # Number of albums per page

    def get_queryset(self): # Search with Relationships
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(titre__icontains=search_query) |
                Q(artiste__icontains=search_query) |
                Q(genre__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs): 
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class AlbumDetailView(DetailView):
    model = Album
    template_name = 'music/album_detail.html'
    context_object_name = 'album'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['songs'] = self.object.songs.all() #gets all songs related to this album
        return context


class AlbumCreateView(CreateView):
    model = Album
    template_name = 'music/album_form.html'
    fields = ['titre', 'artiste', 'genre', 'date_sortie', 'pochette']
    success_url = reverse_lazy('music:album_list') # evaluates when needed


class AlbumUpdateView(UpdateView):
    model = Album
    template_name = 'music/album_form.html'
    fields = ['titre', 'artiste', 'genre', 'date_sortie', 'pochette']
    success_url = reverse_lazy('music:album_list')


class AlbumDeleteView(DeleteView):
    model = Album
    template_name = 'music/album_confirm_delete.html'
    success_url = reverse_lazy('music:album_list')


#song views
class SongListView(ListView):
    model = Song
    template_name = 'music/song_list.html'
    context_object_name = 'songs'
    paginate_by = 20

    def get_queryset(self): #Search with Relationships
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(titre__icontains=search_query) |
                Q(album__titre__icontains=search_query) |
                Q(album__artiste__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['playlists'] = Playlist.objects.all()
        return context


class SongDetailView(DetailView):
    model = Song
    template_name = 'music/song_detail.html'
    context_object_name = 'song'


class SongCreateView(CreateView):
    model = Song
    template_name = 'music/song_form.html'
    fields = ['album', 'titre', 'duree', 'piste']
    success_url = reverse_lazy('music:song_list')


class SongUpdateView(UpdateView):
    model = Song
    template_name = 'music/song_form.html'
    fields = ['album', 'titre', 'duree', 'piste']
    success_url = reverse_lazy('music:song_list')


class SongDeleteView(DeleteView):
    model = Song
    template_name = 'music/song_confirm_delete.html'
    success_url = reverse_lazy('music:song_list')


#playlist views
class PlaylistListView(ListView):
    model = Playlist
    template_name = 'music/playlist_list.html'
    context_object_name = 'playlists'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(nom__icontains=search_query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class PlaylistDetailView(DetailView):
    model = Playlist
    template_name = 'music/playlist_detail.html'
    context_object_name = 'playlist'


class PlaylistCreateView(CreateView):
    model = Playlist
    template_name = 'music/playlist_form.html'
    fields = ['nom', 'description']
    success_url = reverse_lazy('music:playlist_list')


class PlaylistUpdateView(UpdateView):
    model = Playlist
    template_name = 'music/playlist_form.html'
    fields = ['nom', 'description']
    success_url = reverse_lazy('music:playlist_list')


class PlaylistDeleteView(DeleteView):
    model = Playlist
    template_name = 'music/playlist_confirm_delete.html'
    success_url = reverse_lazy('music:playlist_list')


class PlaylistAddSongView(UpdateView):
    model = Playlist
    template_name = 'music/playlist_add_song.html'
    fields = ['songs'] # multi-select widget for songs
    success_url = reverse_lazy('music:playlist_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['all_songs'] = Song.objects.all()
        return context

#function-based view
def SongAddToPlaylistView(request, pk):
    """Add a specific song to a selected playlist"""
    song = get_object_or_404(Song, pk=pk)
    
    if request.method == 'POST':
        playlist_id = request.POST.get('playlist_id')
        if playlist_id:
            playlist = get_object_or_404(Playlist, pk=playlist_id)
            playlist.songs.add(song)
    
    return redirect('music:song_list')