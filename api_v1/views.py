from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Track
from .serializers import TrackSerializer

class TrackViewSet(viewsets.ModelViewSet):
    """CRUD для треков с поддержкой массовых операций и фильтрацией."""
    serializer_class = TrackSerializer
    queryset = Track.objects.all()

    def get_queryset(self):
        qs = super().get_queryset()
        genre = self.request.query_params.get('genre')
        artist = self.request.query_params.get('artist')
        year_from = self.request.query_params.get('year_from')
        year_to = self.request.query_params.get('year_to')
        bpm_min = self.request.query_params.get('bpm_min')

        if genre:
            qs = qs.filter(genre__name__icontains=genre)
        if artist:
            qs = qs.filter(artist__icontains=artist)
        if year_from:
            qs = qs.filter(release_year__gte=year_from)
        if year_to:
            qs = qs.filter(release_year__lte=year_to)
        if bpm_min:
            qs = qs.filter(bpm__gte=bpm_min)
        return qs

    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            ids = [item.get('id') for item in request.data if item.get('id')]
            instances = list(Track.objects.filter(id__in=ids))
            serializer = self.get_serializer(instances, data=request.data, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            ids = [item.get('id') for item in request.data if item.get('id')]
            instances = list(Track.objects.filter(id__in=ids))
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        ids = request.query_params.get('ids')
        if ids:
            Track.objects.filter(id__in=ids.split(',')).delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return super().destroy(request, *args, **kwargs)