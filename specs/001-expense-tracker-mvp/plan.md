# Implementation Plan: Expense Tracker MVP

**Branch**: `001-expense-tracker-mvp`
**Date**: 2026-01-04
**Spec**: [specs/001-expense-tracker-mvp/spec.md](specs/001-expense-tracker-mvp/spec.md)
**Input**: Feature specification from `/specs/001-expense-tracker-mvp/spec.md`

## Summary

This plan outlines the technical implementation for the "Smart Expense Tracker" MVP. The application will be a multi-page Streamlit web app using a SQLite database for storage and the Gemini API for AI-powered expense categorization. The development will follow a test-driven development (TDD) approach.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: Streamlit, google-generativeai, pandas, pytest
**Storage**: SQLite
**Testing**: pytest
**Target Platform**: Web browser
**Project Type**: Web application (Streamlit)
**Performance Goals**: Interactive UI with dashboard loading within 5 seconds.
**Constraints**: Adherence to Test-Driven Development (TDD) is mandatory. All data must be isolated per user.
**Scale/Scope**: The initial version will be a functional MVP covering the core user stories defined in the specification.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **I. User-Centric Authentication**: The plan includes secure user registration and login.
- [x] **II. Persistent and Reliable Data Storage**: Data persistence is handled in a reliable SQLite database.
- [x] **III. Intelligent and Intuitive User Experience**: The plan accounts for a clean UI and the emoji categorization feature.
- [x] **IV. Test-First (NON-NEGOTIABLE)**: Tests are planned to be written before the implementation for each module.
- [x] **V. Clear Versioning**: Semantic versioning will be followed for releases.

## Project Structure

### Documentation (this feature)

```text
specs/001-expense-tracker-mvp/
├── plan.md              # This file
├── research.md          # Technology choices and rationale
├── data-model.md        # Database schema
└── tasks.md             # Implementation tasks (to be created by /sp.tasks)
```

### Source Code (repository root)

```text
.
├── src/
│   ├── __init__.py
│   ├── auth.py
│   ├── database.py
│   ├── gemini_client.py
│   └── utils.py
├── pages/
│   ├── 1_Add_Expense.py
│   └── 2_Dashboard.py
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_database.py
│   └── test_gemini_client.py
├── .env
├── app.py
├── requirements.txt
└── README.md
```

**Structure Decision**: A standard multi-page Streamlit application structure is chosen for clarity and modularity. Core business logic is separated into the `src` directory, UI pages are in the `pages` directory, and the main entry point is `app.py`. All tests are co-located in the `tests` directory.

## Step-by-Step Implementation Plan

### Phase 1: Project Setup & Database

1.  **Repository Initialization**: Ensure `.gitignore` is configured for Python (`__pycache__/`, `*.pyc`, `.env`, `*.db`).
2.  **Environment Setup**: Create a virtual environment and install dependencies.
3.  **Create `requirements.txt`**: Pin `streamlit`, `google-generativeai`, `pandas`, and `pytest`.
4.  **Database Module**:
    -   **Test**: Write `tests/test_database.py` to test database creation, table initialization, and CRUD operations for users and expenses.
    -   **Implement**: Create `src/database.py` with functions to connect to the SQLite DB, create tables, and perform all necessary CRUD operations. Ensure connection handling is robust.
5.  **Environment Variables**: Create `.env` file for the Gemini API Key.

### Phase 2: User Authentication

1.  **Authentication Logic**:
    -   **Test**: Write `tests/test_auth.py` to test password hashing/verification and user existence checks.
    -   **Implement**: Create `src/auth.py` containing functions for hashing passwords (e.g., using `hashlib` or `passlib`), verifying passwords, and registering new users.
2.  **UI Implementation**:
    -   **Implement**: In `app.py`, build the main entry point. Display a login/signup form. Use `st.session_state` to manage user authentication status.
    -   **Logic**: On successful login, store user information in the session state. If not logged in, prevent access to other pages.

### Phase 3: Expense Logging & AI Categorization

1.  **Gemini API Client**:
    -   **Test**: Write `tests/test_gemini_client.py` to test the emoji generation logic. Mock the API call to avoid actual API usage during tests.
    -   **Implement**: Create `src/gemini_client.py` with a function that takes an expense description and returns a relevant emoji using the `google-generativeai` library.
2.  **Expense Page UI**:
    -   **Implement**: Create `pages/1_Add_Expense.py`. This page should only be accessible to logged-in users.
    -   **Form**: Build a Streamlit form with input fields for 'Amount', 'Description', and 'Date'.
    -   **Logic**: On form submission, call the database module to save the expense and the Gemini client to get the emoji.

### Phase 4: Analytics Dashboard

1.  **Dashboard UI**:
    -   **Implement**: Create `pages/2_Dashboard.py`. This page should only be accessible to logged-in users.
2.  **Data Fetching**:
    -   **Implement**: Add functions to `src/database.py` to fetch expenses for a user within a given date range.
3.  **Analytics Logic**:
    -   **Implement**: In `pages/2_Dashboard.py`, use `pandas` to process the fetched expense data.
    -   Calculate and display the total expenses for the current month.
    -   Implement the "Study Mode" by grouping data by week and month.
    -   **Visualization**: Use Streamlit's native charting functions (`st.bar_chart`, `st.line_chart`) to display spending trends.