from repository.book_repository import BookRepository
from model.book import Book
from schema import BookCreate, BookResponse, BookUpdate

class BookService():
    def __init__(self):
        self.repository = BookRepository()

    def add_book_db(self, book : BookCreate):
        model = Book(**book.model_dump())
        db_object = self.repository.add_book(model)
        return BookResponse.model_validate(db_object)
    
    def get_book(self):
        books = self.repository.get_book()
        return books

    def get_book_by_id(self, id : int):
        book = self.repository.get_book_by_id(id)
        return book

    def update_book_by_id(self, id : int, book : BookUpdate):
        model = book.model_dump(exclude_unset=True, exclude_none=True)
        db_object = self.repository.update_book_by_id(id, model)
        return BookResponse.model_validate(db_object)

    def delete_book_by_id(self, id : int):
        self.repository.delete_book_by_id(id)