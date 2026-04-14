from modeltranslation.translator import TranslationOptions,register
from .models import Category, Country, City, Director, Actor, Genre, Movie, Review

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)

@register(Country)
class ProductTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('director_bio',)

@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('actor_name', 'actor_bio')

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name', 'descriptions')

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('text',)