# Smart Expense Tracker

This is a Streamlit web application that allows users to track their expenses. It uses a SQLite database to store data and the Gemini API to categorize expenses with emojis.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```
2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```
3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Create a `.env` file and add your Gemini API key:**
    ```
    GEMINI_API_KEY="YOUR_API_KEY"
    ```

## Run the application

```bash
streamlit run app.py
```
