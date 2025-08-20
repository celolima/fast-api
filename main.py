from fastapi import FastAPI, HTTPException
import random
import json
import os

app = FastAPI()

BOOKS_FILE = 'books.json'

BOOKS_DATABASE = []

if os.path.exists(BOOKS_FILE):
    with open(BOOKS_FILE, 'r') as f:
        BOOKS_DATABASE = json.load(f)

@app.get("/")
async def root():
    return "Welcome to bookstore"

@app.get("/list-books")
async def list_books():
    return { "books": BOOKS_DATABASE }

@app.get("/list-books/{index}")
async def list_book_by_index(index: int):
    if index < 0 or index >= len(BOOKS_DATABASE):
        raise HTTPException(404, 'Index out of range')
    return { "book": BOOKS_DATABASE[index] }

@app.get("/list-random-book")
async def list_random_book():
    return { "book": random.choice(BOOKS_DATABASE) }

@app.post("/add-book")
async def add_book(book: str):
    BOOKS_DATABASE.append(book)
    with open (BOOKS_FILE, 'w') as f:
        json.dump(BOOKS_DATABASE, f)
    return { "message": f'Book {book} was added' }