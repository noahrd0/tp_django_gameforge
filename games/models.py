from django.db import models
from django.contrib.auth.models import User


class Game(models.Model):
    """Model representing a generated game concept"""
    
    GENRE_CHOICES = [
        ('rpg', 'RPG'),
        ('fps', 'FPS'),
        ('metroidvania', 'Metroidvania'),
        ('visual_novel', 'Visual Novel'),
        ('platformer', 'Platformer'),
        ('puzzle', 'Puzzle'),
        ('adventure', 'Adventure'),
        ('roguelike', 'Roguelike'),
        ('strategy', 'Strategy'),
        ('horror', 'Horror'),
    ]
    
    AMBIANCE_CHOICES = [
        ('post_apo', 'Post-Apocalyptique'),
        ('onirique', 'Onirique'),
        ('cyberpunk', 'Cyberpunk'),
        ('dark_fantasy', 'Dark Fantasy'),
        ('medieval', 'Médiéval'),
        ('sci_fi', 'Science-Fiction'),
        ('steampunk', 'Steampunk'),
        ('contemporary', 'Contemporain'),
        ('surreal', 'Surréaliste'),
        ('cosmic_horror', 'Cosmic Horror'),
    ]
    
    # Basic Info
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES)
    ambiance = models.CharField(max_length=50, choices=AMBIANCE_CHOICES)
    keywords = models.TextField(help_text="Comma-separated keywords")
    references = models.TextField(blank=True, help_text="Cultural references (optional)")
    
    # Generated Content
    universe_text = models.TextField(blank=True)
    story_act1 = models.TextField(blank=True)
    story_act2 = models.TextField(blank=True)
    story_act3 = models.TextField(blank=True)
    presentation = models.TextField(blank=True, help_text="Game pitch deck")
    
    # Images
    image_character = models.ImageField(upload_to='characters/', blank=True, null=True)
    image_environment = models.ImageField(upload_to='environments/', blank=True, null=True)
    
    # Metadata
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='games')
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_keywords_list(self):
        """Return keywords as a list"""
        return [k.strip() for k in self.keywords.split(',') if k.strip()]


class Character(models.Model):
    """Model representing a game character"""
    
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='characters')
    name = models.CharField(max_length=100)
    class_type = models.CharField(max_length=100, help_text="Character class/type")
    role = models.CharField(max_length=100, help_text="Narrative role")
    background = models.TextField()
    gameplay_description = models.TextField(help_text="Gameplay abilities and mechanics")
    
    def __str__(self):
        return f"{self.name} ({self.game.title})"


class Location(models.Model):
    """Model representing a game location"""
    
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='locations')
    name = models.CharField(max_length=200)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.name} ({self.game.title})"


class Favorite(models.Model):
    """Model representing a user's favorite game"""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'game']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.game.title}"
