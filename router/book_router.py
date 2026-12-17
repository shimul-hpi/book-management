
from fastapi import FastAPI, APIRouter,status
from schema import BookCreate
from service.book_service import BookService, BookUpdate

router = APIRouter(prefix="/books", tags=["Book Managements"])

@router.post(path="/add_book", status_code=status.HTTP_201_CREATED)
def add_book(book : BookCreate):
    service = BookService()
    return service.add_book_db(book)

@router.get(path="/get_book", status_code=status.HTTP_200_OK)
def get_book():
    service = BookService()
    return service.get_book()

@router.get(path="/get_book_by_id/{id}", status_code=status.HTTP_200_OK)
def get_book_by_id(id : int):
    service = BookService()
    return service.get_book_by_id(id)

@router.patch(path="/update_book_by_id/{id}", status_code=status.HTTP_200_OK)
def update_book_by_id(id : int, book : BookUpdate):
    service = BookService()
    return service.update_book_by_id(id, book)

@router.delete(path="/delete_book_by_id/{id}", status_code=status.HTTP_200_OK)
def delete_book(id : int):
    service = BookService()
    service.delete_book_by_id(id)
    return {"M" : "Book added successfully!"}