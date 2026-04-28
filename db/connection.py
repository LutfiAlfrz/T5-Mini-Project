import sqlite3
import os

_DB_PATH = os.path.join(os.path.dirname(__file__), "buku.db")

def _connect() -> sqlite3.Connection:
    return sqlite3.connect(_DB_PATH)

def init_db():
    with _connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS buku (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                kode      TEXT    NOT NULL,
                judul     TEXT    NOT NULL,
                pengarang TEXT    NOT NULL,
                penerbit  TEXT    NOT NULL,
                kategori  TEXT    NOT NULL
            )
        """)
        conn.commit()

def fetch_all() -> list[tuple]:
    with _connect() as conn:
        cur = conn.execute(
            "SELECT id, kode, judul, pengarang, penerbit, kategori FROM buku ORDER BY id"
        )
        return cur.fetchall()

def insert_buku(kode: str, judul: str, pengarang: str, penerbit: str, kategori: str):
    with _connect() as conn:
        conn.execute(
            "INSERT INTO buku (kode, judul, pengarang, penerbit, kategori) VALUES (?, ?, ?, ?, ?)",
            (kode, judul, pengarang, penerbit, kategori),
        )
        conn.commit()

def update_buku(id_buku: int, kode: str, judul: str, pengarang: str, penerbit: str, kategori: str):
    with _connect() as conn:
        conn.execute(
            "UPDATE buku SET kode=?, judul=?, pengarang=?, penerbit=?, kategori=? WHERE id=?",
            (kode, judul, pengarang, penerbit, kategori, id_buku),
        )
        conn.commit()

def delete_buku(id_buku: int):
    with _connect() as conn:
        conn.execute("DELETE FROM buku WHERE id=?", (id_buku,))
        conn.commit()