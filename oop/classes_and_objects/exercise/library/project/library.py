from project.user import User


class Library:
    def __init__(self):
        self.user_records: list = []
        self.books_available: dict = {}
        self.rented_books: dict = {}

    def get_book(self, author: str, book_name: str, days_to_return: int, user: User):
        book = next((b for b in self.books_available if b.name == book_name), None)
        author = next((a for a in self.books_available.keys() if a.name == author), None)
        if author in self.books_available and book in self.books_available:
            self.user_records.append(book)
            self.books_available[author].remove(book_name)
            self.rented_books[author] = book
            return f'{book_name} successfully rented for the next {days_to_return} days!'
        return f'The book "{book_name}" is already rented and will be available in {days_to_return} days!'



