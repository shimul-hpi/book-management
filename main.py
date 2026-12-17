
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database import engine, Base
from model.book import Book
from router.book_router import router

app = FastAPI(title="Book Management Software")

# Create database tables
Base.metadata.create_all(bind=engine)

# Register API router
app.include_router(router)

# Load frontend
app.mount(
    "/",
    StaticFiles(directory="static", html=True),
    name="static"
)
