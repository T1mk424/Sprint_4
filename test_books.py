import pytest

from books import BooksCollector

class TestBooksCollector:

    def test_add_new_book_adds_book(self, collect):
        collect.add_new_book('Преступление и наказание')

        assert collect.get_books_genre() == {'Преступление и наказание': ''}

    def test_add_same_book_twice(self, collect):
            collect.add_new_book('Преступление и наказание')
            collect.add_new_book('Преступление и наказание')

            assert len(collect.get_books_genre()) == 1

    @pytest.mark.parametrize('name, exp',[
            ('T' * 40, True),
            ('T' * 20, True),
            ('T', True),
            ('Книга', True),
            ('T' * 80, False),
            ('T' * 41, False),
            ('', False),
    ]
            
    )
    def test_add_book_with_name_length(self, collect, name, exp):
        collect.add_new_book(name)
        result = bool(collect.get_books_genre())
        assert  result == exp

    def test_set_book_genre(self, collect):
        collect.add_new_book('Преступление и наказание')
        collect.set_book_genre('Преступление и наказание', 'Детективы')

        assert collect.get_book_genre('Преступление и наказание') == 'Детективы'

    def test_set_genre_for_unknown_book(self, collect):
        collect.set_book_genre('Шерлок', 'Детективы')

        assert collect.get_book_genre('Шерлок') is None

    def test_get_book_genre(self, collect):
        collect.add_new_book('Дракула')
        collect.set_book_genre('Дракула', 'Ужасы')

        assert collect.get_book_genre('Дракула') == 'Ужасы'

    def test_get_genre_unknown_book(self, collect):
        assert collect.get_book_genre('Нет книги') is None

    def test_get_books_with_specific_genre(self, collect):
        collect.add_new_book('Дракула')
        collect.set_book_genre('Дракула', 'Ужасы')

        assert collect.get_books_with_specific_genre('Ужасы') == ['Дракула']

    def test_get_books_with_specific_genre_returns_empty_list(self, collect):
        collect.add_new_book('Дракула')
        collect.set_book_genre('Дракула', 'Ужасы')

        assert collect.get_books_with_specific_genre('Фантастика') == []

    def test_get_books_genre(self, collect):
        collect.add_new_book('Дюна')

        assert collect.get_books_genre() == {'Дюна': ''}

    def test_get_books_for_children(self, collect):
        collect.add_new_book('Вий')
        collect.set_book_genre('Вий', 'Ужасы')
        collect.add_new_book('Незнайка на Луне')
        collect.set_book_genre('Незнайка на Луне', 'Фантастика')

        assert collect.get_books_for_children() == ['Незнайка на Луне']

    def test_add_book_in_favorites(self, collect):
        collect.add_new_book('Вий')
        collect.add_book_in_favorites('Вий')

        assert collect.get_list_of_favorites_books() == ['Вий']

    def test_add_book_in_favorites_twice(self, collect):
        collect.add_new_book('Вий')
        collect.add_book_in_favorites('Вий')
        collect.add_book_in_favorites('Вий')

        assert collect.get_list_of_favorites_books() == ['Вий']

    def test_delete_book_from_favorites(self, collect):
        collect.add_new_book('Вий')
        collect.add_book_in_favorites('Вий')
        collect.delete_book_from_favorites('Вий')

        assert collect.get_list_of_favorites_books() == []

    def test_delete_unknown_book_from_favorites(self, collect):
        collect.delete_book_from_favorites('Вий')

        assert collect.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books(self, collect):
        collect.add_new_book('Вий')
        collect.add_book_in_favorites('Вий')

        assert collect.get_list_of_favorites_books() == ['Вий']