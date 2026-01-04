# Data Model: Expense Tracker MVP

## Database Schema

The application will use a SQLite database with the following two tables to store user and expense data.

### `users` table

This table stores the authentication credentials for each user.

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);
```

-   **id**: A unique identifier for each user.
-   **username**: The user's chosen username, which must be unique.
-   **password**: The user's hashed password.

### `expenses` table

This table stores individual expense records, linked to a user.

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    description TEXT NOT NULL,
    date TEXT NOT NULL,
    emoji TEXT,
    FOREIGN KEY (user_id) REFERENCES users (id)
);
```

-   **id**: A unique identifier for each expense.
-   **user_id**: A foreign key that links the expense to the `id` in the `users` table.
-   **amount**: The monetary value of the expense.
-   **description**: A textual description of the expense.
-   **date**: The date the expense occurred, stored as a string in 'YYYY-MM-DD' format.
-   **emoji**: The emoji character assigned to the expense by the AI categorization service.