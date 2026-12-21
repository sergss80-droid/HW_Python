from sqlalchemy import create_engine, text


class SubjectTable:
    __scripts = {
        "select_by_id": text(
            "SELECT * FROM subject WHERE subject_id = :subject_id"
        ),
        "insert": text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:subject_id, :title)"
        ),
        "update": text(
            "UPDATE subject SET subject_title = :title "
            "WHERE subject_id = :subject_id"
        ),
        "delete": text(
            "DELETE FROM subject WHERE subject_id = :subject_id"
        ),
    }

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def get_subject_by_id(self, subject_id):
        with self.__db.connect() as conn:
            result = conn.execute(
                self.__scripts["select_by_id"], {"subject_id": subject_id}
            )
            return result.mappings().all()

    def create_subject(self, subject_id, title):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["insert"],
                {"subject_id": subject_id, "title": title},
            )

    def update_subject(self, subject_id, new_title):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["update"],
                {"subject_id": subject_id, "title": new_title},
            )

    def delete_subject(self, subject_id):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["delete"], {"subject_id": subject_id}
            )
