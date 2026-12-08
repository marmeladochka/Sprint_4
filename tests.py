import pytest
from main import BooksCollector


@pytest.fixture
def collector():
    return BooksCollector()


class TestBooksCollector:

    def test_init_empty_books_genre(self, collector):
        assert collector.books_genre == {}

    def test_init_empty_favorites(self, collector):
        assert collector.favorites == []

    def test_init_five_genres(self, collector):
        assert len(collector.genre) == 5

    def test_init_two_age_rated_genres(self, collector):
        assert len(collector.genre_age_rating) == 2

    @pytest.mark.parametrize('name', ['Война и мир', 'Преступление и наказание', 'А'])
    def test_add_new_book_valid_names(self, collector, name):
        collector.add_new_book(name)
        assert collector.books_genre[name] == ''

    @pytest.mark.parametrize('invalid_name', ['', 'А' * 41])
    def test_add_new_book_invalid_names(self, collector, invalid_name):
        collector.add_new_book(invalid_name)
        assert invalid_name not in collector.books_genre

    def test_add_new_book_duplicate_keeps_genre(self, collector):
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Фантастика')
        collector.add_new_book('Война и мир')
        assert collector.books_genre['Война и мир'] == 'Фантастика'

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_all_valid_genres(self, collector, genre):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', genre)
        assert collector.books_genre['Книга'] == genre

    def test_set_book_genre_invalid_genre(self, collector):
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Роман')
        assert collector.books_genre['Война и мир'] == ''

    def test_set_book_genre_book_not_exists(self, collector):
        collector.set_book_genre('Несуществующая', 'Фантастика')
        assert 'Несуществующая' not in collector.books_genre

    def test_get_book_genre_returns_correct_value(self, collector):
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', 'Фантастика')
        assert collector.get_book_genre('Война и мир') == 'Фантастика'

    @pytest.mark.parametrize('genre', ['Фантастика', 'Комедии', 'Мультфильмы'])
    def test_get_books_with_specific_genre(self, collector, genre):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_new_book('Книга 3')
        collector.set_book_genre('Книга 1', genre)
        collector.set_book_genre('Книга 2', genre)
        collector.set_book_genre('Книга 3', 'Ужасы')
        result = collector.get_books_with_specific_genre(genre)
        assert sorted(result) == ['Книга 1', 'Книга 2']

    def test_get_books_genre_returns_full_dict(self, collector):
        collector.add_new_book('Война и мир')
        collector.add_new_book('Преступление и наказание')
        result = collector.get_books_genre()
        assert result == {'Война и мир': '', 'Преступление и наказание': ''}

    def test_get_books_for_children_excludes_age_rated(self, collector):
        collector.add_new_book('Мультфильм')
        collector.add_new_book('Ужастик')
        collector.add_new_book('Детектив')
        collector.add_new_book('Комедия')
        collector.set_book_genre('Мультфильм', 'Мультфильмы')
        collector.set_book_genre('Ужастик', 'Ужасы')
        collector.set_book_genre('Детектив', 'Детективы')
        collector.set_book_genre('Комедия', 'Комедии')
        result = collector.get_books_for_children()
        assert set(result) == {'Мультфильм', 'Комедия'}

    def test_add_book_in_favorites_success(self, collector):
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        assert 'Война и мир' in collector.favorites

    def test_add_book_in_favorites_book_not_exists(self, collector):
        collector.add_book_in_favorites('Несуществующая')
        assert 'Несуществующая' not in collector.favorites

    def test_add_book_in_favorites_duplicate_not_added(self, collector):
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        assert collector.favorites.count('Война и мир') == 1

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        collector.delete_book_from_favorites('Война и мир')
        assert 'Война и мир' not in collector.favorites

    def test_get_list_of_favorites_books(self, collector):
        collector.add_new_book('Война и мир')
        collector.add_new_book('Преступление и наказание')
        collector.add_book_in_favorites('Война и мир')
        collector.add_book_in_favorites('Преступление и наказание')
        result = collector.get_list_of_favorites_books()
        assert set(result) == {'Война и мир', 'Преступление и наказание'}