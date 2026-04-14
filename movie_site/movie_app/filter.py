from django_filters.rest_framework import FilterSet
from .models import Movie

class MovieFilter(FilterSet):
    class Meta:
        model = Movie
        fields = {
            'country': ['exact'],
            'director': ['exact'],
            'actor': ['exact'],
            'genre': ['exact'],
            'year': ['gt', 'lt'],
        }














