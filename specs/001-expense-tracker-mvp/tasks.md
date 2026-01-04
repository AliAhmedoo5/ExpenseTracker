# Tasks: Expense Tracker MVP

**Input**: Design documents from `/specs/001-expense-tracker-mvp/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md

**Tests**: Test-Driven Development (TDD) is required. Each feature will have a test task followed by an implementation task.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per `plan.md` (src, pages, tests directories).
- [x] T002 Create virtual environment and `requirements.txt` with `streamlit`, `google-generativeai`, `pandas`, `pytest`, `python-dotenv`.
- [x] T003 Create `.gitignore` for Python projects (`__pycache__/`, `*.pyc`, `.env`, `*.db`).
- [x] T004 Create empty `app.py` as the main entry point.
- [x] T005 Create `.env` file for the `GEMINI_API_KEY`.
- [x] T006 Create empty `__init__.py` in `src/` and `tests/`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [x] T007 [US1] Write failing tests for database creation and table initialization in `tests/test_database.py`.
- [x] T008 [US1] Implement `create_connection` and `create_tables` in `src/database.py` to pass tests.
- [x] T009 [US1] Write failing tests for user CRUD operations in `tests/test_database.py`.
- [x] T010 [US1] Implement user CRUD functions (`create_user`, `get_user`) in `src/database.py` to pass tests.
- [x] T011 [US1] Write failing tests for password hashing and verification in `tests/test_auth.py`.
- [x] T012 [US1] Implement `hash_password` and `verify_password` in `src/auth.py` to pass tests.
- [x] T013 Write failing tests for expense CRUD operations in `tests/test_database.py`.
- [x] T014 Implement expense CRUD functions (`create_expense`, `get_expenses_by_user`) in `src/database.py` to pass tests.

---

## Phase 3: User Story 1 - Secure User Access (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to be able to sign up for a new account and log in with my credentials, so that I can manage my expenses in a secure, private environment.

**Independent Test**: A user can create a new account, log out, and log back in. Another user cannot log in with incorrect credentials or access the first user's data.

### Implementation for User Story 1

- [x] T015 [US1] Implement signup and login UI forms in `app.py` using `st.tabs`.
- [x] T016 [US1] Implement session state management in `app.py` for authentication.
- [x] T017 [US1] Connect UI to `src/auth.py` and `src/database.py` to handle user registration and login.
- [x] T018 [US1] Implement logout functionality in `app.py`.

---

## Phase 4: User Story 2 - Expense Logging (Priority: P1)

**Goal**: As a logged-in user, I want to submit a form to log a new expense with its amount, a description, and the date it occurred, so I can accurately track my spending.

**Independent Test**: A logged-in user can fill out the expense form, submit it, and see the new expense added to their records.

### Implementation for User Story 2

- [x] T019 [US2] Create `pages/1_Add_Expense.py` with a form for amount, description, and date.
- [x] T020 [US2] Add logic to `pages/1_Add_Expense.py` to only be visible to logged-in users.
- [x] T021 [US2] Implement form submission logic to save the expense to the database via `src/database.py`.
- [x] T022 [US2] Add input validation for the expense form (e.g., amount is numeric).

---

## Phase 5: User Story 3 - AI-Powered Categorization (Priority: P2)

**Goal**: As a logged-in user, when I add a new expense, I want the system to automatically analyze the description and assign a relevant emoji, so I can visually and quickly identify the expense category.

**Independent Test**: After a user submits an expense with a description like "Weekly groceries", the record appears with an appropriate emoji like "🛒".

### Implementation for User Story 3

- [x] T023 [US3] Write failing tests for the Gemini API client in `tests/test_gemini_client.py`, mocking the API call.
- [x] T024 [US3] Implement `get_emoji_for_description` in `src/gemini_client.py` to pass the tests.
- [x] T025 [US3] Integrate `gemini_client.py` into `pages/1_Add_Expense.py` to get and save the emoji on new expense creation.
- [x] T026 [US3] Implement fallback to a default emoji if the Gemini API call fails.

---

## Phase 6: User Story 4 - Spending Analytics (Priority: P2)

**Goal**: As a logged-in user, I want to view a dashboard that displays my total spending for the current month, groups expenses by week and month, and shows visualizations of my spending habits over time.

**Independent Test**: A user with multiple expense records can visit the dashboard and see an accurate total for the current month and at least one chart showing spending over a period.

### Implementation for User Story 4

- [x] T027 [US4] Create `pages/2_Dashboard.py`, visible only to logged-in users.
- [x] T028 [US4] Implement data fetching from `src/database.py` to get all expenses for the current user.
- [x] T029 [US4] In `pages/2_Dashboard.py`, use `pandas` to calculate and display the total expenses for the current month.
- [x] T030 [US4] Implement "Study Mode" to group expenses by week and month using `pandas`.
- [x] T031 [US4] Use Streamlit charting functions (`st.bar_chart` or `st.line_chart`) to visualize spending trends.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories.

- [x] T032 Create `README.md` with instructions on how to set up and run the application.
- [x] T033 [P] Add docstrings and comments to all functions and modules.
- [x] T034 [P] Review and refactor code for clarity and performance.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion.
  - User stories can then proceed sequentially in priority order (US1 -> US2 -> US3 -> US4).
- **Polish (Final Phase)**: Depends on all user stories being complete.

### Within Each User Story

- Tests MUST be written and FAIL before implementation.
- Core implementation before integration.

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. Complete Phase 4: User Story 2
5. **STOP and VALIDATE**: Test US1 and US2 independently.

### Incremental Delivery

1.  Complete Setup + Foundational -> Foundation ready.
2.  Add User Story 1 -> Test independently.
3.  Add User Story 2 -> Test independently -> Deploy/Demo (MVP!).
4.  Add User Story 3 -> Test independently.
5.  Add User Story 4 -> Test independently.