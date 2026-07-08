# Book Management API

A REST API built with **FastAPI** to manage book records. This project demonstrates the fundamentals of RESTful API development using CRUD operations.

## Features

* Add a new book
* Retrieve all books
* Retrieve a book by ID
* Update book information
* Delete a book
* Count total books

## Tech Stack

* Python
* FastAPI
* Pydantic

## API Endpoints

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| GET    | `/`                | Welcome message   |
| GET    | `/books`           | Get all books     |
| GET    | `/books/count`     | Count total books |
| GET    | `/books/{book_id}` | Get a book by ID  |
| POST   | `/books`           | Add a new book    |
| PUT    | `/books/{book_id}` | Update a book     |
| DELETE | `/books/{book_id}` | Delete a book     |

## Run the Project

Install the required packages:

```bash
pip install -r requirements.txt
```

Start the development server:

```bash
uvicorn main:app --reload
```

Open the API documentation:

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

## Learning Objectives

This project demonstrates:

* REST API development with FastAPI
* CRUD operations
* Path parameters
* Pydantic data models
* Request handling in Python
