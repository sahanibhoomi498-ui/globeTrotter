import sqlite3

DATABASE_NAME = "globetrotter.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE_NAME)

    connection.row_factory = sqlite3.Row

    return connection