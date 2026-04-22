
from django.db import models
from django.urls import reverse

class Album(models.Model):
    titre = models.CharField('Titre', max_length=200)
    artiste = models.CharField('Artiste', max_length=200)
    genre = models.CharField('Genre', max_length=100, blank=True)
    date_sortie = models.DateField('Date de sortie', blank=True, null=True)
    pochette = models.ImageField('Pochette', upload_to='covers/', blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta: # Model Configuration
        ordering = ['artiste', 'titre'] # Default sort order
        verbose_name = 'Album'
        verbose_name_plural = 'Albums'

    def __str__(self):# Defines how the object appears as a string in admin/debug
        return f"{self.artiste} - {self.titre}"

    def get_absolute_url(self): # Used automatically after form submissions to redirect to the detail page
        return reverse('music:album_detail', kwargs={'pk': self.pk})


class Song(models.Model):
    # Foreign key to Album 
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='songs')
    
    titre = models.CharField('Titre', max_length=200)
    duree = models.CharField('Durée', max_length=10, blank=True) 
    piste = models.IntegerField('Numéro de piste', blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['piste', 'titre']
        verbose_name = 'Chanson'
        verbose_name_plural = 'Chansons'

    def __str__(self):
        return f"{self.titre} - {self.album.artiste}"


class Playlist(models.Model):
    nom = models.CharField('Nom de la playlist', max_length=100)
    description = models.TextField('Description', blank=True)
    songs = models.ManyToManyField(Song, related_name='playlists', blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nom']
        verbose_name = 'Playlist'
        verbose_name_plural = 'Playlists'

    def __str__(self):
        return self.nom

    def nombre_songs(self):
        return self.songs.count()