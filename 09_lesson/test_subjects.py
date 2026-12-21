import os
from subject_table import SubjectTable

DB_CONNECTION = os.getenv(
    "DB_CONNECTION",
    "postgresql://postgres:2703@localhost:5432/postgres",
)
db = SubjectTable(DB_CONNECTION)


def test_add_subject():
    subject_id = 9991
    title = "Автотестирование"

    db.create_subject(subject_id, title)
    rows = db.get_subject_by_id(subject_id)

    db.delete_subject(subject_id)

    assert len(rows) == 1
    assert rows[0]["subject_title"] == title


def test_update_subject():
    subject_id = 9992
    initial_title = "Старое название"
    updated_title = "Новое название"

    db.create_subject(subject_id, initial_title)
    db.update_subject(subject_id, updated_title)
    rows = db.get_subject_by_id(subject_id)

    db.delete_subject(subject_id)

    assert len(rows) == 1
    assert rows[0]["subject_title"] == updated_title


def test_delete_subject():
    subject_id = 9993
    title = "Предмет на удаление"

    db.create_subject(subject_id, title)
    db.delete_subject(subject_id)
    rows = db.get_subject_by_id(subject_id)

    assert len(rows) == 0
