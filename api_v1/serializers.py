from rest_framework import serializers
from .models import Genre, Track

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class TrackSerializer(serializers.ModelSerializer):
    # При чтении отдаём название жанра, при записи принимаем только ID
    genre_name = serializers.CharField(source='genre.name', read_only=True)
    genre_id = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(), source='genre', write_only=True, required=False
    )

    class Meta:
        model = Track
        fields = [
            'id', 'title', 'artist', 'duration_sec', 
            'release_year', 'bpm', 'genre_name', 'genre_id', 'created_at'
        ]