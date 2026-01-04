# Research: Expense Tracker MVP

**Purpose**: To document the technology choices for the project, as specified in the initial request.

## Decisions

### Language: Python 3.10+
-   **Decision**: Use Python 3.10+.
-   **Rationale**: The user explicitly requested it. It's a modern, widely-supported version with a rich ecosystem of libraries.

### UI Framework: Streamlit
-   **Decision**: Use Streamlit for the web application framework.
-   **Rationale**: The user explicitly requested it. Streamlit is excellent for rapidly developing data-centric applications and dashboards with pure Python. The multi-page app feature will be used for modularity.

### Database: SQLite
-   **Decision**: Use SQLite via Python's built-in `sqlite3` module.
-   **Rationale**: The user explicitly requested it. SQLite is a serverless, self-contained, transactional SQL database engine that is ideal for small to medium-sized applications and requires no separate server process.

### AI Integration: Google Generative AI (Gemini)
-   **Decision**: Use the `google-generativeai` library to interact with the Gemini API.
-   **Rationale**: The user explicitly requested it for AI-powered emoji generation.

### Testing: Pytest
-   **Decision**: Use `pytest` for testing.
-   **Rationale**: `pytest` is a mature, feature-rich testing framework for Python. It simplifies test writing with its use of plain assert statements and powerful fixture model, making it a great choice for adhering to the TDD requirement.