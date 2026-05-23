from django.db import models

class Genre(models.Model):
    """Жанр музыки (Рок, Поп, Джаз и т.д.)"""
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Track(models.Model):
    """Музыкальный трек"""
    title = models.CharField(max_length=255)
    artist = models.CharField(max_length=255)
    duration_sec = models.PositiveIntegerField()  # Длительность в секундах
    release_year = models.PositiveIntegerField()  # Год выпуска
    bpm = models.PositiveIntegerField(blank=True, null=True)  # Темп (не обязателен)
    
    # Связь с жанром: если жанр удалят, у трека genre станет пустым (SET_NULL)
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, related_name='tracks')
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.artist}"