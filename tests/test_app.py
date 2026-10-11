
import json

import app as library_app


def test_get_books_returns_all_books():
    client = library_app.app.test_client()

    response = client.get("/books")

    assert response.status_code == 200
    assert response.is_json

    books = response.get_json()
    assert len(books) > 0
    assert any(book["title"] == "The Hobbit" for book in books)


def test_get_books_file_not_found(monkeypatch, tmp_path):
    missing_file = tmp_path / "missing_books.txt"
    monkeypatch.setattr(library_app, "BOOKS_FILE", missing_file)

    client = library_app.app.test_client()
    response = client.get("/books")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Books data file not found"
    }


def test_get_books_invalid_json(monkeypatch, tmp_path):
    invalid_file = tmp_path / "books.txt"
    invalid_file.write_text("{invalid json", encoding="utf-8")

    monkeypatch.setattr(library_app, "BOOKS_FILE", invalid_file)

    client = library_app.app.test_client()
    response = client.get("/books")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Invalid books data format"
    }