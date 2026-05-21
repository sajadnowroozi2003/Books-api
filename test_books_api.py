from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_book():
    response = client.post(
        "/books", json={"title": "Clean Code", "author": "Robert Martin", "year": 2008}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Clean Code"


def test_get_missing_book():
    response = client.get("/books/9999")

    assert response.status_code == 404
