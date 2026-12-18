import sqlite3
import os

DB_PATH = os.path.join("instance", "career_dna.db")


def get_connection():
    os.makedirs("instance", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            skills TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_student(name, skills):
    connection = get_connection()

    connection.execute(
        "INSERT INTO students (name, skills) VALUES (?, ?)",
        (name, ", ".join(skills))
    )

    connection.commit()
    connection.close()

import sqlite3
import os

DB_PATH = os.path.join("instance", "career_dna.db")


def get_connection():
    os.makedirs("instance", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            skills TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_student(name, skills):
    connection = get_connection()

    connection.execute(
        "INSERT INTO students (name, skills) VALUES (?, ?)",
        (name, ", ".join(skills))
    )

    connection.commit()
    connection.close()
