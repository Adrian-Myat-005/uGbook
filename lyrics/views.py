from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Artist, Album, Song

def home(request):
    latest_songs = Song.objects.order_by('-created_at')[:10]
    featured_artists = Artist.objects.order_by('?')[:6] # Random 6
    return render(request, 'lyrics/home.html', {
        'latest_songs': latest_songs,
        'featured_artists': featured_artists
    })

def search(request):
    query = request.GET.get('q')
    songs = []
    artists = []
    albums = []
    
    if query:
        songs = Song.objects.filter(Q(title__icontains=query) | Q(lyrics__icontains=query))
        artists = Artist.objects.filter(name__icontains=query)
        albums = Album.objects.filter(title__icontains=query)
    
    return render(request, 'lyrics/search_results.html', {
        'query': query,
        'songs': songs,
        'artists': artists,
        'albums': albums
    })

def song_detail(request, song_id):
    song = get_object_or_404(Song, pk=song_id)
    return render(request, 'lyrics/song_detail.html', {'song': song})

def artist_list(request):
    artists = Artist.objects.all().order_by('name')
    return render(request, 'lyrics/artist_list.html', {'artists': artists})

def artist_detail(request, artist_id):
    artist = get_object_or_404(Artist, pk=artist_id)
    return render(request, 'lyrics/artist_detail.html', {'artist': artist})

def album_detail(request, album_id):
    album = get_object_or_404(Album, pk=album_id)
    return render(request, 'lyrics/album_detail.html', {'album': album})
