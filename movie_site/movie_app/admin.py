from django.contrib import admin
from .models import (UserProfile, Category, Country, City, Company, Director, Actor, Genre, Movie,
                     Moment, MovieLanguage, Rating, Review, MovieLike, Favorite, FavoriteMovie, History)

from modeltranslation.admin import TranslationAdmin

@admin.register(Category, Country, City, Director, Actor, Genre, Movie, Review)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(UserProfile)
admin.site.register(MovieLanguage)
admin.site.register(Rating)
admin.site.register(Company)
admin.site.register(Moment)
admin.site.register(MovieLike)
admin.site.register(Favorite)
admin.site.register(FavoriteMovie)
admin.site.register(History)
