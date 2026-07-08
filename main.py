from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: float


books: List[Book] = []

@app.get("/")
def read_data():
    return {"message": "Welcome to Books Store"}

@app.get("/books")
def get_books_data():
    return books

@app.get("/books/count")
def count_books():
    result = len(books)
    return {"total books ": result}

@app.get("/books/{book_id}")
def get_books_data(book_id: int):
    for book in books:               # enumerate is useful in PUT and Delete....Enumerate gives both index and value.
        if book.id == book_id:
            return book
    return{"error": "No such book found"}

@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return book


@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book.id == book_id:
            books[index] = updated_book
            return updated_book
    return {"error": "Book not found"}

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book.id == book_id:
            deleted_book = books.pop(index)
            return deleted_book
    return {"error": "Book not found"}