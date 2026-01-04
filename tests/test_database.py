import sqlite3
import pytest
from src.database import create_connection, create_tables, create_user, get_user, create_expense, get_expenses_by_user

def test_create_connection():
    conn = create_connection(":memory:")
    assert conn is not None
    conn.close()

def test_create_tables():
    conn = create_connection(":memory:")
    create_tables(conn)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    assert cursor.fetchone() is not None
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='expenses'")
    assert cursor.fetchone() is not None
    conn.close()

def test_create_user():
    conn = create_connection(":memory:")
    create_tables(conn)
    create_user(conn, "testuser", "password123")
    user = get_user(conn, "testuser")
    assert user is not None
    assert user[1] == "testuser"
    conn.close()

def test_create_expense():
    conn = create_connection(":memory:")
    create_tables(conn)
    user_id = create_user(conn, "testuser", "password123")
    create_expense(conn, user_id, 10.5, "Coffee", "2026-01-04", "☕️")
    expenses = get_expenses_by_user(conn, user_id)
    assert len(expenses) == 1
    assert expenses[0][2] == 10.5
    assert expenses[0][3] == "Coffee"
    conn.close()
