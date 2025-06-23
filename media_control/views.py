from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils import timezone
from .models import MediaItem, Playlist, PlaylistItem, PlaybackHistory
from django.db import models

# Create your views here.

def media_home(request):
    return render(request, 'media_control/media_home.html')

class MediaItemListView(ListView):
    model = MediaItem
    template_name = 'media_control/media_list.html'
    context_object_name = 'media_items'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset()
        media_type = self.request.GET.get('type')
        search = self.request.GET.get('search')

        if media_type:
            queryset = queryset.filter(media_type=media_type)
        if search:
            queryset = queryset.filter(title__icontains=search) | queryset.filter(artist__icontains=search)

        return queryset.filter(is_active=True)

class MediaItemDetailView(DetailView):
    model = MediaItem
    template_name = 'media_control/media_detail.html'
    context_object_name = 'media_item'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['playlists'] = Playlist.objects.filter(is_active=True)
        context['recent_playbacks'] = self.object.playbackhistory_set.all()[:5]
        return context

class PlaylistListView(ListView):
    model = Playlist
    template_name = 'media_control/playlist_list.html'
    context_object_name = 'playlists'
    paginate_by = 10

    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

class PlaylistDetailView(DetailView):
    model = Playlist
    template_name = 'media_control/playlist_detail.html'
    context_object_name = 'playlist'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['items'] = self.object.playlistitem_set.all().select_related('media_item')
        return context

class PlaylistCreateView(CreateView):
    model = Playlist
    template_name = 'media_control/playlist_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('media_control:playlist_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Playlist created successfully.')
        return response

class PlaylistUpdateView(UpdateView):
    model = Playlist
    template_name = 'media_control/playlist_form.html'
    fields = ['name', 'description', 'is_active']
    success_url = reverse_lazy('media_control:playlist_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Playlist updated successfully.')
        return response

def add_to_playlist(request, media_id, playlist_id):
    media_item = get_object_or_404(MediaItem, pk=media_id)
    playlist = get_object_or_404(Playlist, pk=playlist_id)
    
    # Get the highest position in the playlist
    last_position = playlist.playlistitem_set.aggregate(models.Max('position'))['position__max'] or 0
    
    # Create new playlist item
    PlaylistItem.objects.create(
        playlist=playlist,
        media_item=media_item,
        position=last_position + 1
    )
    
    messages.success(request, f'Added {media_item.title} to {playlist.name}')
    return redirect('media_control:media_detail', pk=media_id)

def remove_from_playlist(request, playlist_id, item_id):
    playlist = get_object_or_404(Playlist, pk=playlist_id)
    playlist_item = get_object_or_404(PlaylistItem, pk=item_id, playlist=playlist)
    
    # Delete the playlist item
    playlist_item.delete()
    
    # Reorder remaining items
    for index, item in enumerate(playlist.playlistitem_set.all().order_by('position'), 1):
        item.position = index
        item.save()
    
    messages.success(request, 'Item removed from playlist')
    return redirect('media_control:playlist_detail', pk=playlist_id)

def start_playback(request, media_id, playlist_id=None):
    media_item = get_object_or_404(MediaItem, pk=media_id)
    playlist = get_object_or_404(Playlist, pk=playlist_id) if playlist_id else None
    
    # Create new playback history entry
    PlaybackHistory.objects.create(
        media_item=media_item,
        playlist=playlist
    )
    
    messages.success(request, f'Started playing {media_item.title}')
    return redirect('media_control:media_detail', pk=media_id)

def end_playback(request, history_id):
    history = get_object_or_404(PlaybackHistory, pk=history_id)
    history.ended_at = timezone.now()
    history.completed = True
    history.save()
    
    messages.success(request, 'Playback ended')
    return redirect('media_control:media_detail', pk=history.media_item.id)
