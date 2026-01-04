import sqlite3

def create_connection(db_file):
    """ create a database connection to a SQLite database """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_tables(conn):
    """ create tables in the SQLite database """
    try:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            );
        """)
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                date TEXT NOT NULL,
                emoji TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            );
        """)
    except sqlite3.Error as e:
        print(e)

def create_user(conn, username, password):
    """Create a new user"""
    sql = ''' INSERT INTO users(username,password)
              VALUES(?,?) '''
    cur = conn.cursor()
    try:
        cur.execute(sql, (username, password))
        conn.commit()
        return cur.lastrowid
    except sqlite3.IntegrityError:
        raise ValueError("User already exists")

def get_user(conn, username):
    """Get a user by username"""
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=?", (username,))
    return cur.fetchone()

def create_expense(conn, user_id, amount, description, date, emoji):
    """Create a new expense"""
    sql = ''' INSERT INTO expenses(user_id,amount,description,date,emoji)
              VALUES(?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, (user_id, amount, description, date, emoji))
    conn.commit()
    return cur.lastrowid

def get_expenses_by_user(conn, user_id):
    """Query all rows in the expenses table"""
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses WHERE user_id=?", (user_id,))
    return cur.fetchall()

