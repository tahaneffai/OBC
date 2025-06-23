from django.contrib import admin
from .models import MediaItem, Playlist, PlaylistItem, PlaybackHistory

@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'media_type', 'duration', 'is_active', 'created_at')
    list_filter = ('media_type', 'is_active', 'created_at')
    search_fields = ('title', 'artist')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(PlaylistItem)
class PlaylistItemAdmin(admin.ModelAdmin):
    list_display = ('playlist', 'media_item', 'position', 'created_at')
    list_filter = ('playlist', 'created_at')
    search_fields = ('playlist__name', 'media_item__title')
    readonly_fields = ('created_at',)

@admin.register(PlaybackHistory)
class PlaybackHistoryAdmin(admin.ModelAdmin):
    list_display = ('media_item', 'playlist', 'started_at', 'ended_at', 'completed')
    list_filter = ('completed', 'started_at')
    search_fields = ('media_item__title', 'playlist__name')
    readonly_fields = ('started_at', 'ended_at')
