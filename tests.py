import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # установка жанра по умолчанию
    def test_add_new_book_check_genre_success(self, collection):
        the_book = 'Осень Патриарха'
        collection.add_new_book(the_book)
        assert collection.get_book_genre(the_book) == ''
    
    # тест граничных условий в наименовании книги 0 символов и больше 40
    @pytest.mark.parametrize('book', 
                             ['', 'НаименованиеКнигиБолееЧемИзСорокаСимволов']
                             )
    def test_add_new_book_add_incorrect_name_not_added(self, book, collection):
        collection.add_new_book(book)
        assert len(collection.get_books_genre()) == 0

    # тест на невозможность добавления одинаковых книг
    def test_add_new_books_with_same_names_not_added(self,collection):
        books = ['Автостопом по галактике', 'Автостопом по галактике']
        for book in books:
            collection.add_new_book(book)
        assert len(collection.get_books_genre()) == 1

    # тест на добавление жанра из списка genre для книги
    def test_set_book_genre_added(self, collection):
        the_book = '13 сказка'
        genre = 'Детективы'
        collection.add_new_book(the_book)
        collection.set_book_genre(the_book, genre)
        assert collection.get_book_genre(the_book) == genre

    # тест на невозможность добавления жанра не из списка genre для книги
    def test_set_book_genre_not_in_list_not_added(self, collection):
        the_book = 'Американский психопат'
        wrong_genre = 'Триллер'
        collection.add_new_book(the_book)
        collection.set_book_genre(the_book, wrong_genre)
        assert collection.get_book_genre(the_book) == ''

    # тест вывода книг для детей
    def test_get_books_for_children_success(self, collection_books):
        children_books = collection_books.get_books_for_children()
        assert len(children_books) == 3 and children_books == ['Автостопом по галактике', 'Винни Пух', 'Сказки народов мира']

    # добавление книги в избранное
    def test_add_a_book_to_favorites_success(self, collection):
        the_book = 'Осень Патриарха'
        collection.add_new_book(the_book)
        collection.add_book_in_favorites(the_book)
        favorites = collection.get_list_of_favorites_books()
        assert len(favorites) == 1 and favorites[0] == the_book

    # удаление книги из избранного
    def test_removing_a_book_from_favorites_success(self, collection):
        the_book = 'Властелин колец'
        collection.add_new_book(the_book)
        collection.add_book_in_favorites(the_book)
        collection.delete_book_from_favorites(the_book)
        assert len(collection.get_list_of_favorites_books()) == 0

    # подучение списка книг из избранного
    def test_get_list_of_favorites_books_return_correct_list(self, collection):
        books = ['Дюна', 'Земля обетованная', '1984']
        for book in books:
            collection.add_new_book(book)
            collection.add_book_in_favorites(book)
        favorites = collection.get_list_of_favorites_books()
        assert len(favorites) == 3
        assert favorites == books