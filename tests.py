import pytest
from main import BooksCollector


@pytest.fixture
def collector():
    """Каждому тесту выдаём новый экземпляр BooksCollector."""
    return BooksCollector()


class TestBooksCollector:

    @pytest.mark.parametrize('book', ['Властелин колец', 'Книга теней'])
    def test_add_new_book_add_book(self, collector, book):
        """Книга добавляется, у новой книги жанр по умолчанию пустой."""
        collector.add_new_book(book)

        assert collector.get_book_genre(book) == ''

    def test_add_new_two_books(self, collector):
        """В словаре книг две записи после добавления двух разных книг."""
        collector.add_new_book('Властелин колец')
        collector.add_new_book('Книга теней')

        assert len(collector.get_books_genre()) == 2

    def test_set_book_genre(self, collector):
        """Жанр корректно устанавливается для существующих книг."""
        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Фантастика')

        collector.add_new_book('Книга теней')
        collector.set_book_genre('Книга теней', 'Ужасы')

        assert collector.get_book_genre('Властелин колец') == 'Фантастика'
        assert collector.get_book_genre('Книга теней') == 'Ужасы'

    def test_get_book_genre_existing_book(self, collector):
        """get_book_genre возвращает жанр для существующей книги."""
        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Фантастика')

        assert collector.get_book_genre('Властелин колец') == 'Фантастика'

    def test_get_book_genre_if_genre_false(self, collector):
        """
        Попытка установить жанр, которого нет в списке допустимых,
        не меняет жанр книги.
        """
        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Драма')  # жанра нет в self.genre

        assert collector.get_book_genre('Властелин колец') != 'Драма'

    def test_get_books_for_children(self, collector):
        """Книги с возрастным рейтингом не попадают в список книг для детей."""
        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Фантастика')  # можно детям

        collector.add_new_book('Книга теней')
        collector.set_book_genre('Книга теней', 'Ужасы')  # в genre_age_rating

        assert collector.get_books_for_children() == ['Властелин колец']

    def test_add_book_in_favorites(self, collector):
        """Книга, находящаяся в коллекции, добавляется в избранное."""
        collector.add_new_book('Властелин колец')
        collector.add_book_in_favorites('Властелин колец')

        assert 'Властелин колец' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_and_delete(self, collector):
        """Книга удаляется из избранного."""
        collector.add_new_book('Властелин колец')
        collector.add_book_in_favorites('Властелин колец')

        collector.delete_book_from_favorites('Властелин колец')

        assert collector.get_list_of_favorites_books() == []

    def test_add_to_favorites_book_not_in_collection(self, collector):
        """Книга, которой нет в коллекции, не добавляется в избранное."""
        collector.add_book_in_favorites('Властелин колец')

        assert collector.get_list_of_favorites_books() == []

    def test_add_book_in_favorite_same_book(self, collector):
        """Одна и та же книга не дублируется в избранном."""
        collector.add_new_book('Властелин колец')
        collector.add_book_in_favorites('Властелин колец')
        collector.add_book_in_favorites('Властелин колец')

        assert len(collector.get_list_of_favorites_books()) == 1

    def test_get_books_with_specific_genre_returns_correct_genre(self, collector):
        """get_books_with_specific_genre возвращает только книги нужного жанра."""
        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Фантастика')

        collector.add_new_book('Ворон')
        collector.set_book_genre('Ворон', 'Ужасы')

        books = collector.get_books_with_specific_genre('Фантастика')

        assert 'Властелин колец' in books
        assert 'Ворон' not in books