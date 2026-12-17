from model.book import Book
from database import LocalSession
from fastapi import HTTPException

class BookRepository():
    def __init__(self):
        self.connection = LocalSession()

    def add_book(self, book : Book):
        self.connection.add(book)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(book)

        return book
    def get_book(self):
        books = self.connection.query(Book).all()
        if books is None:
            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )
        return books 

    def get_book_by_id(self, id : int):
        book = self.connection.query(Book).filter(Book.id == id).first()
        if book is None:
            raise HTTPException(
                    status_code=404,
                    detail="Book not found"
                )

        return book

    def update_book_by_id(self, id : int, data : dict):
        book = self.connection.query(Book).filter(Book.id == id).first()

        if book is None:
            raise HTTPException(
                    status_code=404,
                    detail="Book not found"
                )
        for key, value in data.items():
            setattr(book,key,value)

        self.connection.commit()
        self.connection.refresh(book)
        
        return book

    def delete_book_by_id(self, id : int):
        self.connection.query(Book).filter(Book.id == id).delete()
        self.connection.commit()

    
        