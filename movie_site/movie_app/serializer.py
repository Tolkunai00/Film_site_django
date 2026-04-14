from rest_framework import serializers
from .models import (UserProfile, Category, Country, City, Company, Director, Actor, Genre, Movie,
                     Moment, MovieLanguage, Review, Rating, ReviewLike, MovieLike, Favorite, FavoriteMovie, History)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name', 'last_name']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class CompanyListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['company_name']

class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name']

class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']

class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']

class MovieListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields =['id', 'movie_image', 'movie_name', 'year', 'country', 'city', 'movie_time', 'genre', 'status_movie']

class GenreDetailSerializer(serializers.ModelSerializer):
    genre_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Genre
        fields = ['genre_name', 'genre_movie']

class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Director
        fields = ['director_image', 'director_name', 'director_movie', 'director_bio', 'director_age']

class ActorDetailSerializer(serializers.ModelSerializer):
    actor_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_image', 'actor_name', 'actor_movie', 'actor_bio', 'actor_age',]

class CountryDetailSerializer(serializers.ModelSerializer):
    country_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Country
        fields = ['country_name', 'country_movie']

class CityDetailSerializer(serializers.ModelSerializer):
    city_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'city_movie']

class CompanyDetailSerializer(serializers.ModelSerializer):
    company_movie = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Company
        fields = ['company_name', 'company_movie']

class MomentSerializer(serializers.ModelSerializer):
    moment_movie = MovieListSerializer(many=True)
    class Meta:
        model = Moment
        fields = ['moment_movie', 'movie_moments']

class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['language', 'video']

class ReviewListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['user', 'text', 'create_date']

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['user', 'stars']

class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = ['user', 'like']

class ReviewDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    movie = MovieListSerializer(read_only=True)
    review_like = ReviewLikeSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['user', 'text', 'create_date', 'movie', 'parent', 'review_like']

class MovieLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLike
        fields = ['user', 'like']

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'

class MovieDetailSerializer(serializers.ModelSerializer):
    director = DirectorListSerializer(many=True)
    actor = ActorListSerializer(many=True)
    country = CountryListSerializer(many=True)
    city = CityListSerializer(many=True)
    genre = GenreListSerializer(many=True)
    review_course = ReviewListSerializer(many=True, read_only=True)
    movie_like = MovieLikeSerializer(many=True)
    movie_rating = RatingSerializer(many=True, read_only=True)
    class Meta:
        model = Movie
        fields =['movie_image', 'movie_name', 'year', 'country', 'movie_time', 'movie_trailer', 'genre',
                 'status_movie', 'director', 'actor', 'city', 'descriptions', 'company', 'types', 'review_course', 'movie_like',
                 'movie_rating']



