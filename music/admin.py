from django.contrib import admin
from .models import Album, Song, Playlist

class SongInline(admin.TabularInline):
    model = Song
    extra = 1

@admin.register(Album) #makes this model visible in admin
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('titre', 'artiste', 'genre', 'date_sortie', 'date_creation')
    list_filter = ('genre', 'artiste')
    search_fields = ('titre', 'artiste')
    ordering = ('artiste', 'titre') # Default sort order
    inlines = [SongInline]  # Allows adding songs directly from album page

@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ('titre', 'album', 'duree', 'piste')
    list_filter = ('album',)
    search_fields = ('titre', 'album__titre', 'album__artiste')

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('nom', 'nombre_songs', 'date_creation')
    search_fields = ('nom',)
    filter_horizontal = ('songs',)  # Nice widget for many-to-many