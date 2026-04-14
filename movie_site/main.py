# populate_movie_database.py
# Запуск: python manage.py shell < populate_movie_database.py
# Или создайте management command

import os
import django
from datetime import datetime, date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_site.settings')
django.setup()

from django.contrib.auth import get_user_model
from movie_app.models import (
    Category, Country, City, Company, Director, Actor,
    Genre, Movie, Rating, Review, ReviewLike, MovieLike,
    Favorite, FavoriteMovie, History, Moment, MovieLanguage
)

UserProfile = get_user_model()


def clear_data():
    """Очистка существующих данных"""
    print("Clearing existing data...")
    Movie.objects.all().delete()
    MovieLanguage.objects.all().delete()
    Moment.objects.all().delete()
    History.objects.all().delete()
    FavoriteMovie.objects.all().delete()
    Favorite.objects.all().delete()
    MovieLike.objects.all().delete()
    ReviewLike.objects.all().delete()
    Review.objects.all().delete()
    Rating.objects.all().delete()
    Genre.objects.all().delete()
    Actor.objects.all().delete()
    Director.objects.all().delete()
    Company.objects.all().delete()
    City.objects.all().delete()
    Country.objects.all().delete()
    Category.objects.all().delete()
    UserProfile.objects.filter(is_superuser=False).delete()
    print("Data cleared!")


def create_users():
    """Создание пользователей"""
    print("Creating users...")
    users_data = [
        {'username': 'john_doe', 'email': 'john@example.com', 'first_name': 'John', 'last_name': 'Doe', 'age': 28,
         'phone_number': '+996555123456'},
        {'username': 'maria_smith', 'email': 'maria@example.com', 'first_name': 'Maria', 'last_name': 'Smith',
         'age': 32, 'phone_number': '+996555234567'},
        {'username': 'alex_johnson', 'email': 'alex@example.com', 'first_name': 'Alex', 'last_name': 'Johnson',
         'age': 25, 'phone_number': '+996555345678'},
        {'username': 'emma_brown', 'email': 'emma@example.com', 'first_name': 'Emma', 'last_name': 'Brown', 'age': 30,
         'phone_number': '+996555456789'},
        {'username': 'david_lee', 'email': 'david@example.com', 'first_name': 'David', 'last_name': 'Lee', 'age': 35,
         'phone_number': '+996555567890'},
    ]

    users = []
    for data in users_data:
        user = UserProfile.objects.create_user(
            username=data['username'],
            email=data['email'],
            password='password123',
            first_name=data['first_name'],
            last_name=data['last_name'],
            age=data['age'],
            phone_number=data['phone_number']
        )
        users.append(user)
    print(f"Created {len(users)} users")
    return users


def create_categories():
    """Создание категорий"""
    print("Creating categories...")
    categories_data = [
        {'category_name_en': 'Movies', 'category_name_ru': 'Фильмы'},
        {'category_name_en': 'TV Series', 'category_name_ru': 'Сериалы'},
        {'category_name_en': 'Documentaries', 'category_name_ru': 'Документальные'},
        {'category_name_en': 'Animation', 'category_name_ru': 'Анимация'},
        {'category_name_en': 'Short Films', 'category_name_ru': 'Короткометражки'},
    ]

    categories = []
    for data in categories_data:
        category = Category.objects.create(**data)
        categories.append(category)
    print(f"Created {len(categories)} categories")
    return categories


def create_countries():
    """Создание стран"""
    print("Creating countries...")
    countries_data = [
        {'country_name_en': 'USA', 'country_name_ru': 'США'},
        {'country_name_en': 'United Kingdom', 'country_name_ru': 'Великобритания'},
        {'country_name_en': 'France', 'country_name_ru': 'Франция'},
        {'country_name_en': 'Germany', 'country_name_ru': 'Германия'},
        {'country_name_en': 'Japan', 'country_name_ru': 'Япония'},
        {'country_name_en': 'South Korea', 'country_name_ru': 'Южная Корея'},
    ]

    countries = []
    for data in countries_data:
        country = Country.objects.create(**data)
        countries.append(country)
    print(f"Created {len(countries)} countries")
    return countries


def create_cities(countries):
    """Создание городов"""
    print("Creating cities...")
    cities_data = [
        {'city_name_en': 'Los Angeles', 'city_name_ru': 'Лос-Анджелес', 'countries': [0]},
        {'city_name_en': 'New York', 'city_name_ru': 'Нью-Йорк', 'countries': [0]},
        {'city_name_en': 'London', 'city_name_ru': 'Лондон', 'countries': [1]},
        {'city_name_en': 'Paris', 'city_name_ru': 'Париж', 'countries': [2]},
        {'city_name_en': 'Tokyo', 'city_name_ru': 'Токио', 'countries': [4]},
        {'city_name_en': 'Seoul', 'city_name_ru': 'Сеул', 'countries': [5]},
    ]

    cities = []
    for data in cities_data:
        country_indices = data.pop('countries')
        city = City.objects.create(
            city_name_en=data['city_name_en'],
            city_name_ru=data['city_name_ru']
        )
        for idx in country_indices:
            city.country.add(countries[idx])
        cities.append(city)
    print(f"Created {len(cities)} cities")
    return cities


def create_companies(countries):
    """Создание кинокомпаний"""
    print("Creating companies...")
    companies_data = [
        {'company_name': 'Warner Bros.', 'countries': [0]},
        {'company_name': 'Universal Pictures', 'countries': [0]},
        {'company_name': 'Paramount Pictures', 'countries': [0]},
        {'company_name': 'Studio Ghibli', 'countries': [4]},
        {'company_name': 'BBC Films', 'countries': [1]},
        {'company_name': 'Lionsgate', 'countries': [0]},
    ]

    companies = []
    for data in companies_data:
        country_indices = data.pop('countries')
        company = Company.objects.create(company_name=data['company_name'])
        for idx in country_indices:
            company.country.add(countries[idx])
        companies.append(company)
    print(f"Created {len(companies)} companies")
    return companies


def create_directors():
    """Создание режиссеров"""
    print("Creating directors...")
    directors_data = [
        {
            'director_name': 'Christopher Nolan',
            'director_bio_en': 'British-American filmmaker known for his complex narratives and innovative visual style.',
            'director_bio_ru': 'Британско-американский режиссер, известный своими сложными повествованиями и новаторским визуальным стилем.',
            'director_age': 54,
        },
        {
            'director_name': 'Quentin Tarantino',
            'director_bio_en': 'American filmmaker known for stylized violence, extended dialogue and ensemble casts.',
            'director_bio_ru': 'Американский режиссер, известный стилизованным насилием, развернутыми диалогами и ансамблевым составом.',
            'director_age': 61,
        },
        {
            'director_name': 'Denis Villeneuve',
            'director_bio_en': 'Canadian filmmaker known for his atmospheric sci-fi films and thrillers.',
            'director_bio_ru': 'Канадский режиссер, известный своими атмосферными научно-фантастическими фильмами и триллерами.',
            'director_age': 57,
        },
        {
            'director_name': 'Hayao Miyazaki',
            'director_bio_en': 'Japanese animator and co-founder of Studio Ghibli, master of animated storytelling.',
            'director_bio_ru': 'Японский аниматор и сооснователь Studio Ghibli, мастер анимационного повествования.',
            'director_age': 83,
        },
        {
            'director_name': 'Greta Gerwig',
            'director_bio_en': 'American actress and filmmaker, known for her work on Lady Bird and Barbie.',
            'director_bio_ru': 'Американская актриса и режиссер, известная своими работами над фильмами "Леди Бёрд" и "Барби".',
            'director_age': 41,
        },
    ]

    directors = []
    for data in directors_data:
        director = Director.objects.create(**data)
        directors.append(director)
    print(f"Created {len(directors)} directors")
    return directors


def create_actors():
    """Создание актеров"""
    print("Creating actors...")
    actors_data = [
        {
            'actor_name': 'Leonardo DiCaprio',
            'actor_bio_en': 'American actor and film producer, known for his versatile roles and environmental activism.',
            'actor_bio_ru': 'Американский актер и кинопродюсер, известный своими разнообразными ролями и экологической активностью.',
            'actor_age': 50,
        },
        {
            'actor_name': 'Margot Robbie',
            'actor_bio_en': 'Australian actress and producer, acclaimed for her roles in diverse films.',
            'actor_bio_ru': 'Австралийская актриса и продюсер, известная своими ролями в разнообразных фильмах.',
            'actor_age': 34,
        },
        {
            'actor_name': 'Cillian Murphy',
            'actor_bio_en': 'Irish actor known for his work in both blockbusters and independent cinema.',
            'actor_bio_ru': 'Ирландский актер, известный своими работами как в блокбастерах, так и в независимом кино.',
            'actor_age': 48,
        },
        {
            'actor_name': 'Timothée Chalamet',
            'actor_bio_en': 'American-French actor known for his roles in coming-of-age dramas and epic films.',
            'actor_bio_ru': 'Американско-французский актер, известный своими ролями в драмах взросления и эпических фильмах.',
            'actor_age': 29,
        },
        {
            'actor_name': 'Florence Pugh',
            'actor_bio_en': 'English actress known for her powerful performances in period pieces and contemporary dramas.',
            'actor_bio_ru': 'Английская актриса, известная своими мощными выступлениями в исторических и современных драмах.',
            'actor_age': 29,
        },
        {
            'actor_name': 'Ryan Gosling',
            'actor_bio_en': 'Canadian actor known for his roles in romantic dramas and action films.',
            'actor_bio_ru': 'Канадский актер, известный своими ролями в романтических драмах и боевиках.',
            'actor_age': 44,
        },
    ]

    actors = []
    for data in actors_data:
        actor = Actor.objects.create(**data)
        actors.append(actor)
    print(f"Created {len(actors)} actors")
    return actors


def create_genres(categories):
    """Создание жанров"""
    print("Creating genres...")
    genres_data = [
        {'genre_name_en': 'Action', 'genre_name_ru': 'Боевик', 'category': 0},
        {'genre_name_en': 'Drama', 'genre_name_ru': 'Драма', 'category': 0},
        {'genre_name_en': 'Science Fiction', 'genre_name_ru': 'Научная фантастика', 'category': 0},
        {'genre_name_en': 'Thriller', 'genre_name_ru': 'Триллер', 'category': 0},
        {'genre_name_en': 'Comedy', 'genre_name_ru': 'Комедия', 'category': 0},
        {'genre_name_en': 'Fantasy', 'genre_name_ru': 'Фэнтези', 'category': 0},
    ]

    genres = []
    for data in genres_data:
        category_idx = data.pop('category')
        genre = Genre.objects.create(
            genre_name_en=data['genre_name_en'],
            genre_name_ru=data['genre_name_ru'],
            category=categories[category_idx]
        )
        genres.append(genre)
    print(f"Created {len(genres)} genres")
    return genres


def create_movies(countries, cities, companies, directors, actors, genres):
    """Создание фильмов"""
    print("Creating movies...")
    movies_data = [
        {
            'movie_name_en': 'Oppenheimer',
            'movie_name_ru': 'Оппенгеймер',
            'year': date(2023, 7, 21),
            'countries': [0, 1],
            'directors': [0],
            'actors': [2],
            'cities': [0, 1],
            'companies': [0],
            'genres': [1, 3],
            'types': '1080p Ultra',
            'movie_time': 180,
            'descriptions_en': 'The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb.',
            'descriptions_ru': 'История американского ученого Дж. Роберта Оппенгеймера и его роли в разработке атомной бомбы.',
            'movie_trailer': 'https://www.youtube.com/watch?v=uYPbbksJxIg',
            'status_movie': 'вышло',
        },
        {
            'movie_name_en': 'Dune: Part Two',
            'movie_name_ru': 'Дюна: Часть вторая',
            'year': date(2024, 3, 1),
            'countries': [0],
            'directors': [2],
            'actors': [3, 4],
            'cities': [0],
            'companies': [0, 1],
            'genres': [0, 2, 5],
            'types': '1080p Ultra',
            'movie_time': 166,
            'descriptions_en': 'Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.',
            'descriptions_ru': 'Пол Атрейдес объединяется с Чани и фрименами, стремясь отомстить заговорщикам, уничтожившим его семью.',
            'movie_trailer': 'https://www.youtube.com/watch?v=Way9Dexny3w',
            'status_movie': 'вышло',
        },
        {
            'movie_name_en': 'Barbie',
            'movie_name_ru': 'Барби',
            'year': date(2023, 7, 21),
            'countries': [0],
            'directors': [4],
            'actors': [1, 5],
            'cities': [0],
            'companies': [0],
            'genres': [4, 5],
            'types': '1080p',
            'movie_time': 114,
            'descriptions_en': 'Barbie and Ken are having the time of their lives in the colorful and seemingly perfect world of Barbie Land.',
            'descriptions_ru': 'Барби и Кен проводят лучшее время в красочном и на первый взгляд идеальном мире Барби-Ленда.',
            'movie_trailer': 'https://www.youtube.com/watch?v=pBk4NYhWNMM',
            'status_movie': 'вышло',
        },
        {
            'movie_name_en': 'Inception',
            'movie_name_ru': 'Начало',
            'year': date(2010, 7, 16),
            'countries': [0, 1],
            'directors': [0],
            'actors': [0],
            'cities': [0, 2],
            'companies': [0],
            'genres': [0, 2, 3],
            'types': '1080p',
            'movie_time': 148,
            'descriptions_en': 'A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.',
            'descriptions_ru': 'Вор, крадущий корпоративные секреты с помощью технологии проникновения в сны, получает обратную задачу - внедрить идею.',
            'movie_trailer': 'https://www.youtube.com/watch?v=YoHD9XEInc0',
            'status_movie': 'вышло',
        },
        {
            'movie_name_en': 'Spirited Away',
            'movie_name_ru': 'Унесённые призраками',
            'year': date(2001, 7, 20),
            'countries': [4],
            'directors': [3],
            'actors': [],
            'cities': [4],
            'companies': [3],
            'genres': [5],
            'types': '1080p',
            'movie_time': 125,
            'descriptions_en': 'During her family\'s move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits.',
            'descriptions_ru': 'Во время переезда семьи в пригород угрюмая 10-летняя девочка попадает в мир, которым правят боги, ведьмы и духи.',
            'movie_trailer': 'https://www.youtube.com/watch?v=ByXuk9QqQkk',
            'status_movie': 'вышло',
        },
    ]

    movies = []
    for data in movies_data:
        country_indices = data.pop('countries')
        director_indices = data.pop('directors')
        actor_indices = data.pop('actors')
        city_indices = data.pop('cities')
        company_indices = data.pop('companies')
        genre_indices = data.pop('genres')

        movie = Movie.objects.create(
            movie_name_en=data['movie_name_en'],
            movie_name_ru=data['movie_name_ru'],
            year=data['year'],
            types=data['types'],
            movie_time=data['movie_time'],
            descriptions_en=data['descriptions_en'],
            descriptions_ru=data['descriptions_ru'],
            movie_trailer=data['movie_trailer'],
            status_movie=data['status_movie']
        )

        for idx in country_indices:
            movie.country.add(countries[idx])
        for idx in director_indices:
            movie.director.add(directors[idx])
        for idx in actor_indices:
            movie.actor.add(actors[idx])
        for idx in city_indices:
            movie.city.add(cities[idx])
        for idx in company_indices:
            movie.company.add(companies[idx])
        for idx in genre_indices:
            movie.genre.add(genres[idx])

        movies.append(movie)
    print(f"Created {len(movies)} movies")
    return movies


def create_ratings(users, movies):
    """Создание рейтингов"""
    print("Creating ratings...")
    ratings_data = [
        {'user': 0, 'movie': 0, 'stars': 10},
        {'user': 1, 'movie': 0, 'stars': 9},
        {'user': 2, 'movie': 1, 'stars': 10},
        {'user': 3, 'movie': 1, 'stars': 8},
        {'user': 4, 'movie': 2, 'stars': 7},
        {'user': 0, 'movie': 3, 'stars': 10},
        {'user': 1, 'movie': 4, 'stars': 9},
    ]

    ratings = []
    for data in ratings_data:
        rating = Rating.objects.create(
            user=users[data['user']],
            movie=movies[data['movie']],
            stars=data['stars']
        )
        ratings.append(rating)
    print(f"Created {len(ratings)} ratings")
    return ratings


def create_reviews(users, movies):
    """Создание отзывов"""
    print("Creating reviews...")
    reviews_data = [
        {
            'user': 0,
            'movie': 0,
            'text_en': 'Absolutely brilliant! Cillian Murphy delivers an Oscar-worthy performance. A masterpiece!',
            'text_ru': 'Абсолютно блестяще! Киллиан Мёрфи выдает достойное Оскара выступление. Шедевр!',
            'parent': None
        },
        {
            'user': 1,
            'movie': 0,
            'text_en': 'The cinematography and sound design are incredible. Best film of 2023!',
            'text_ru': 'Кинематография и звуковой дизайн невероятны. Лучший фильм 2023 года!',
            'parent': None
        },
        {
            'user': 2,
            'movie': 1,
            'text_en': 'Denis Villeneuve has done it again! The visuals are stunning and the story is captivating.',
            'text_ru': 'Дени Вильнёв снова это сделал! Визуальная часть потрясающая, а история увлекательная.',
            'parent': None
        },
        {
            'user': 3,
            'movie': 2,
            'text_en': 'Fun and colorful! Great message about self-discovery. Margot Robbie is perfect as Barbie.',
            'text_ru': 'Весело и красочно! Отличное послание о самопознании. Марго Робби идеальна в роли Барби.',
            'parent': None
        },
        {
            'user': 4,
            'movie': 3,
            'text_en': 'Mind-bending and original. Nolan at his best. Still thinking about this movie years later.',
            'text_ru': 'Умопомрачительно и оригинально. Нолан в лучшей форме. До сих пор думаю об этом фильме спустя годы.',
            'parent': None
        },
    ]

    reviews = []
    for data in reviews_data:
        review = Review.objects.create(
            user=users[data['user']],
            movie=movies[data['movie']],
            text_en=data['text_en'],
            text_ru=data['text_ru'],
            parent=data['parent']
        )
        reviews.append(review)
    print(f"Created {len(reviews)} reviews")
    return reviews


def create_favorites(users, movies):
    """Создание избранного"""
    print("Creating favorites...")

    favorites = []
    for user in users[:3]:
        favorite = Favorite.objects.create(user=user)
        favorites.append(favorite)

    favorite_movies_data = [
        {'favorite': 0, 'movies': [0, 3]},
        {'favorite': 1, 'movies': [1, 4]},
        {'favorite': 2, 'movies': [2, 3]},
    ]

    for data in favorite_movies_data:
        for movie_idx in data['movies']:
            FavoriteMovie.objects.create(
                favorite=favorites[data['favorite']],
                movie=movies[movie_idx]
            )

    print(f"Created {len(favorites)} favorites with movies")
    return favorites


def create_history(users, movies):
    """Создание истории просмотров"""
    print("Creating history...")
    history_data = [
        {'user': 0, 'movie': 0},
        {'user': 0, 'movie': 3},
        {'user': 1, 'movie': 1},
        {'user': 1, 'movie': 4},
        {'user': 2, 'movie': 2},
        {'user': 3, 'movie': 0},
    ]

    history = []
    for data in history_data:
        h = History.objects.create(
            user=users[data['user']],
            movie=movies[data['movie']]
        )
        history.append(h)
    print(f"Created {len(history)} history records")
    return history


def populate_database():
    """Основная функция для заполнения базы данных"""
    print("Starting database population...")
    print("=" * 50)

    # Раскомментируйте следующую строку, если хотите очистить данные перед заполнением
    # clear_data()

    users = create_users()
    categories = create_categories()
    countries = create_countries()
    cities = create_cities(countries)
    companies = create_companies(countries)
    directors = create_directors()
    actors = create_actors()
    genres = create_genres(categories)
    movies = create_movies(countries, cities, companies, directors, actors, genres)
    ratings = create_ratings(users, movies)
    reviews = create_reviews(users, movies)
    favorites = create_favorites(users, movies)
    history = create_history(users, movies)

    print("=" * 50)
    print("Database population completed successfully!")
    print(f"Total created:")
    print(f"  - Users: {len(users)}")
    print(f"  - Categories: {len(categories)}")
    print(f"  - Countries: {len(countries)}")
    print(f"  - Cities: {len(cities)}")
    print(f"  - Companies: {len(companies)}")
    print(f"  - Directors: {len(directors)}")
    print(f"  - Actors: {len(actors)}")
    print(f"  - Genres: {len(genres)}")
    print(f"  - Movies: {len(movies)}")
    print(f"  - Ratings: {len(ratings)}")
    print(f"  - Reviews: {len(reviews)}")
    print(f"  - Favorites: {len(favorites)}")
    print(f"  - History: {len(history)}")


if __name__ == '__main__':
    populate_database()