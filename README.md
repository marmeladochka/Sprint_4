# Финальный проект 4-го спринта: BooksCollector

## Реализованные тесты

### test_init_default_state
### test_add_new_book_valid_names
### test_add_new_book_name_too_long
### test_add_new_book_empty_name
### test_add_new_book_duplicate_keeps_genre
### test_set_book_genre_all_valid_genres
### test_set_book_genre_invalid_genre
### test_set_book_genre_book_not_exists
### test_get_book_genre_returns_correct_value
### test_get_books_with_specific_genre
### test_get_books_genre_returns_full_dict
### test_get_books_for_children_excludes_age_rated
### test_add_book_in_favorites_success
### test_add_book_in_favorites_book_not_exists
### test_add_book_in_favorites_duplicate_not_added
### test_delete_book_from_favorites
### test_get_list_of_favorites_books

## Запуск тестов
```bash
pytest -v tests.py