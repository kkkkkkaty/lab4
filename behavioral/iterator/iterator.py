# Паттерн Итератор (Iterator)
# Позволяет последовательно обходить элементы коллекции

class BookCollection:
    """Коллекция книг"""
    def __init__(self):
        self._books = []
    
    def add_book(self, book):
        """Добавить книгу в коллекцию"""
        self._books.append(book)
    
    def __iter__(self):
        """Возвращает итератор для коллекции"""
        return BookIterator(self._books)

class BookIterator:
    """Итератор для коллекции книг"""
    def __init__(self, books):
        self._books = books  # Ссылка на коллекцию
        self._index = 0      # Текущая позиция
    
    def __next__(self):
        """Возвращает следующий элемент"""
        if self._index < len(self._books):
            # Есть еще книги
            book = self._books[self._index]
            self._index += 1
            return book
        else:
            # Книги закончились
            raise StopIteration

# Пример использования
if __name__ == "__main__":
    # Создаем коллекцию
    library = BookCollection()
    library.add_book("Война и мир")
    library.add_book("Преступление и наказание")
    library.add_book("Мастер и Маргарита")
    
    # Обходим с помощью итератора
    print("Книги в библиотеке:")
    for book in library:
        print(f"  - {book}")
    
    # Можно и вручную
    print("\nРучной обход:")
    iterator = iter(library)
    try:
        while True:
            print(f"  - {next(iterator)}")
    except StopIteration:
        print("Конец списка")
