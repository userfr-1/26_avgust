from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from .models import Movie, Actor
from .serializers import MovieSerializer, ActorSerializer


class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer


    @action(detail=False, methods=['get'])
    def by_years(self, request):
        start = request.query_params.get('start')
        end = request.query_params.get('end')

        if start and end:
            movies = Movie.objects.filter(year__range=(start, end))
        elif start:
            movies = Movie.objects.filter(year=start)
        else:
            return Response({"error": "start yoki start va end yilni yuboring"})

        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)


    @action(detail=False, methods=['get'])
    def few_actors(self, request):
        movies = Movie.objects.annotate(num_actors=Count('actor')).filter(num_actors__lt=3)
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)