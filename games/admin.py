from django.contrib import admin
from .models import Game, Character, Location, Favorite


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['title', 'genre', 'ambiance', 'author', 'is_public', 'created_at']
    list_filter = ['genre', 'ambiance', 'is_public', 'created_at']
    search_fields = ['title', 'keywords', 'author__username']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ['name', 'class_type', 'role', 'game']
    list_filter = ['class_type', 'role']
    search_fields = ['name', 'game__title']


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'game']
    search_fields = ['name', 'game__title']


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'game', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'game__title']
    date_hierarchy = 'created_at'
