from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

books: dict[int, dict] = {}
next_id = 1


class Book(BaseModel):
    title: str
    author: str
    year: int


@app.get("/books")
def get_books():
    return books


@app.post("/books", status_code=201)
def create_book(book: Book):
    global next_id
    books[next_id] = book.model_dump()

    response = {"id": next_id, **book.model_dump()}

    next_id += 1

    return response


@app.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")

    return books[book_id]


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")

    del books[book_id]
