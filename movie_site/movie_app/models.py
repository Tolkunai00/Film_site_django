from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(80)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField()
    date_register = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name

class Country(models.Model):
    country_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.country_name

class City(models.Model):
    city_name = models.CharField(max_length=64, unique=True)
    country = models.ManyToManyField(Country)

    def __str__(self):
        return self.city_name

class Company(models.Model):
    company_name = models.CharField(max_length=62, unique=True)
    country = models.ManyToManyField(Country)

    def __str__(self):
        return self.company_name

class Director(models.Model):
    director_name = models.CharField(max_length=64)
    director_bio = models.TextField()
    director_age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(100)],
                                                    null=True, blank=True)
    director_image = models.ImageField(upload_to='director_photo/')

    def __str__(self):
        return f'{self.director_name}, {self.director_age}'

class Actor(models.Model):
    actor_name = models.CharField(max_length=64)
    actor_bio = models.TextField()
    actor_age = models.PositiveSmallIntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)],
                                                null=True, blank=True)
    actor_image = models.ImageField(upload_to='actor_photo/')

    def __str__(self):
        return self.actor_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=32, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.genre_name

class Movie(models.Model):
    movie_name = models.CharField(max_length=64)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name='country_movie')
    director = models.ManyToManyField(Director, related_name='director_movie')
    actor = models.ManyToManyField(Actor, related_name='actor_movie')
    city = models.ManyToManyField(City, related_name='city_movie')
    company = models.ManyToManyField(Company, related_name='company_movie')
    genre = models.ManyToManyField(Genre, related_name='genre_movie')
    TYPES_CHOICES = (
        ('360p', '360p'),
        ('480p', '480p'),
        ('720p', '720p'),
        ('1080p', '1080p'),
        ('1080p Ultra', '1080p Ultra')
    )
    types = models.CharField(max_length=12, choices=TYPES_CHOICES, default='760p')
    movie_time = models.PositiveSmallIntegerField()
    descriptions = models.TextField()
    movie_trailer = models.URLField()
    movie_image = models.ImageField('movie_photo/')
    STATUS_MOVIE = (
        ('вышло', 'вышло'),
        ('выходить', 'выходить'),
        ('в релизе', 'в релизе'),
    )
    status_movie = models.CharField(max_length=24, choices=STATUS_MOVIE)

    def __str__(self):
        return self.movie_name

class Moment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='moment_movie')
    movie_moments = models.ImageField(upload_to='movie_moments/')

    def __str__(self):
        return self.movie

class MovieLanguage(models.Model):
    language = models.CharField(max_length=32)
    video = models.FileField(upload_to='movie_video/')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    def __str__(self):
        return self.language

class Rating(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_rating')
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)],
                                             null=True, blank=True)

    def __str__(self):
        return f'{self.user}, {self.stars}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='review_course')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.create_date}'

class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_like')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return self.like

class MovieLike(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_like')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return self.like

class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.user

class FavoriteMovie(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.favorite}, {self.movie}'

class History(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user
