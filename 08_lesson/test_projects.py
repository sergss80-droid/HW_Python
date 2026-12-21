import os
import uuid
import pytest
from projects_api import ProjectsApi

BASE_URL = "https://yougile.com"
# Перед коммитом в репозиторий очистите значения в кавычках!
LOGIN = os.getenv("YOUGILE_LOGIN", "sergss80@rambler.ru")
PASSWORD = os.getenv("YOUGILE_PASSWORD", "_______")


@pytest.fixture(scope="session")
def api():
    if not LOGIN or not PASSWORD:
        pytest.fail("Укажите LOGIN и PASSWORD в файле test_projects.py")
    client = ProjectsApi(BASE_URL)
    client.authorize(LOGIN, PASSWORD)
    return client


@pytest.fixture
def created_project_id(api):
    unique_title = f"Autotest Project {uuid.uuid4().hex[:6]}"
    response = api.create_project({"title": unique_title})
    assert response.status_code == 201
    project_id = response.json()["id"]

    yield project_id

    # Очистка: помечаем проект удаленным после завершения теста
    api.update_project(project_id, {"deleted": True})


# --- [POST] /api-v2/projects ---

def test_create_project_positive(api):
    title = f"New Project {uuid.uuid4().hex[:6]}"
    response = api.create_project({"title": title})

    assert response.status_code == 201
    body = response.json()
    assert "id" in body

    api.update_project(body["id"], {"deleted": True})


def test_create_project_negative_empty_title(api):
    response = api.create_project({"title": ""})

    assert response.status_code == 400


# --- [GET] /api-v2/projects/{id} ---

def test_get_project_positive(api, created_project_id):
    response = api.get_project_by_id(created_project_id)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created_project_id
    assert "title" in body


def test_get_project_negative_not_found(api):
    invalid_id = "00000000-0000-0000-0000-000000000000"
    response = api.get_project_by_id(invalid_id)

    assert response.status_code == 404


# --- [PUT] /api-v2/projects/{id} ---

def test_update_project_positive(api, created_project_id):
    new_title = f"Updated Title {uuid.uuid4().hex[:6]}"
    response = api.update_project(created_project_id, {"title": new_title})

    assert response.status_code == 200
    assert response.json()["id"] == created_project_id

    get_res = api.get_project_by_id(created_project_id)
    assert get_res.json()["title"] == new_title


def test_update_project_negative_not_found(api):
    invalid_id = "00000000-0000-0000-0000-000000000000"
    response = api.update_project(invalid_id, {"title": "Valid Title"})

    assert response.status_code == 404
