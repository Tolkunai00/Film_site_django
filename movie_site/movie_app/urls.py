from django.urls import path, include
from .views import (UserProfileViewSet, UserProfileSimpleListAPIView,CategoryListAPIView, CountryListAPIView, CityListAPIView,
                    DirectorListAPIView,DirectorDetailAPIView, ActorListAPIView, ActorDetailAPIView, GenreListView, GenreDetailAPIView,
                    MomentViewSet, MovieLanguageListAPIView, ReviewListAPIView, ReviewDetailAPIView, RatingListAPIView, ReviewLikeListAPIView,
                    MovieLikeListAPIView, FavoriteViewSet, FavoriteMovieViewSet,HistoryListAPIView,  MovieDetailAPIView, CompanyListAPIView,
                    MovieListAPIView, CountryDetailAPIView, CityDetailAPIView, CompanyDetailAPIView, RegisterView,CustomLoginView,
                    LogoutView)
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'moment', MomentViewSet)
router.register(r'user', UserProfileViewSet)
router.register(r'favorite', FavoriteViewSet)
router.register(r'favorite_movie', FavoriteMovieViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('user/', UserProfileSimpleListAPIView.as_view(), name='user-list'),
    path('category/', CategoryListAPIView.as_view(), name='category-list'),
    path('country/', CountryListAPIView.as_view(), name='country-list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country-detail'),
    path('city/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('company/', CompanyListAPIView.as_view(), name='company-list'),
    path('company/<int:pk>/', CompanyDetailAPIView.as_view(), name='company_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director-list'),
    path('director/<int:pk>/', DirectorDetailAPIView.as_view(), name='director-detail'),
    path('actor/', ActorListAPIView.as_view(), name='actor-list'),
    path('actor/<int:pk>/', ActorDetailAPIView.as_view(), name='actor-detail'),
    path('genre/', GenreListView.as_view(), name='genre-list'),
    path('genre/<int:pk>/', GenreDetailAPIView.as_view(), name='genre-detail'),
    path('movie/', MovieListAPIView.as_view(), name='movie-list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('movie_language/', MovieLanguageListAPIView.as_view(), name='movie_language'),
    path('review/', ReviewListAPIView.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('rating/', RatingListAPIView.as_view(), name='rating-list'),
    path('review/', ReviewLikeListAPIView.as_view(), name='review-like'),
    path('movie_like/', MovieLikeListAPIView.as_view(), name='movie-like'),
    path('history/', HistoryListAPIView.as_view(), name='history'),
]