import pytest
from main import BooksCollector


class TestBooksCollector:


    def test_init_default_state(self):
        collector = BooksCollector()
        assert collector.books_genre == {}
        assert collector.favorites == []
        assert len(collector.genre) == 5
        assert len(collector.genre_age_rating) == 2

    @pytest.mark.parametrize('name', [
        'Война и мир',
        'Преступление и наказание',
        'А'
    ])
    def test_add_new_book_valid_names(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.books_genre
        assert collector.books_genre[name] == ''

    def test_add_new_book_name_too_long(self):
        collector = BooksCollector()
        long_name = 'А' * 41
        collector.add_new_book(long_name)
        assert long_name not in collector.books_genre

    def test_add_new_book_empty_name(self):
        collector = BooksCollector()
        collector.add_new_book('')
        assert '' not in collector.books_genre

    def test_add_new_book_duplicate_keeps_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Фантастика')
        collector.add_new_book('Война и мир')
        assert collector.books_genre['Война и мир'] == 'Фантастика'

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_all_valid_genres(self, genre):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', genre)
        assert collector.books_genre['Книга'] == genre

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Роман')
        assert collector.books_genre['Война и мир'] == ''

    def test_set_book_genre_book_not_exists(self):
        collector = BooksCollector()
        collector.set_book_genre('Несуществующая', 'Фантастика')
        assert 'Несуществующая' not in collector.books_genre

    def test_get_book_genre_returns_correct_value(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Фантастика')
        assert collector.get_book_genre('Война и мир') == 'Фантастика'

    @pytest.mark.parametrize('genre', ['Фантастика', 'Комедии', 'Мультфильмы'])
    def test_get_books_with_specific_genre(self, genre):
        collector = BooksCollector()
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_new_book('Книга 3')
        collector.set_book_genre('Книга 1', genre)
        collector.set_book_genre('Книга 2', genre)
        collector.set_book_genre('Книга 3', 'Ужасы')
        result = collector.get_books_with_specific_genre(genre)
        assert 'Книга 1' in result
        assert 'Книга 2' in result
        assert 'Книга 3' not in result
        assert len(result) == 2

    def test_get_books_genre_returns_full_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_new_book('Преступление и наказание')
        result = collector.get_books_genre()
        assert result == {'Война и мир': '', 'Преступление и наказание': ''}

    def test_get_books_for_children_excludes_age_rated(self):
        collector = BooksCollector()
        collector.add_new_book('Мультфильм')
        collector.add_new_book('Ужастик')
        collector.add_new_book('Детектив')
        collector.add_new_book('Комедия')
        collector.set_book_genre('Мультфильм', 'Мультфильмы')
        collector.set_book_genre('Ужастик', 'Ужасы')
        collector.set_book_genre('Детектив', 'Детективы')
        collector.set_book_genre('Комедия', 'Комедии')
        result = collector.get_books_for_children()
        assert 'Мультфильм' in result
        assert 'Комедия' in result
        assert 'Ужастик' not in result
        assert 'Детектив' not in result

    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        assert 'Война и мир' in collector.favorites

    def test_add_book_in_favorites_book_not_exists(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Несуществующая')
        assert 'Несуществующая' not in collector.favorites

    def test_add_book_in_favorites_duplicate_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        assert collector.favorites.count('Война и мир') == 1

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        collector.delete_book_from_favorites('Война и мир')
        assert 'Война и мир' not in collector.favorites


    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_new_book('Преступление и наказание')
        collector.add_book_in_favorites('Война и мир')
        collector.add_book_in_favorites('Преступление и наказание')
        result = collector.get_list_of_favorites_books()
        assert 'Война и мир' in result
        assert 'Преступление и наказание' in result
        assert len(result) == 2