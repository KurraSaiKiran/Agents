# LangChain + Groq Chatbot

This is a simple chatbot agent integrated with the Groq API and LangSmith for tracing, using LangChain.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Environment Variables**:
    The `.env` file should contain your API keys.
    ```env
    LANGCHAIN_TRACING_V2=true
    LANGCHAIN_API_KEY=...
    GROQ_API_KEY=...
    ```
    *Note: The `.env` file is included in `.gitignore` and will not be pushed to GitHub.*

## Usage

### Command Line Interface
Run the chatbot in the terminal:
```bash
python chatbot.py
```
Type `exit` to quit the chat.

### Web Interface (Streamlit)
To run the chatbot in a web browser:
```bash
streamlit run app.py
```
Or if that doesn't work:
```bash
python -m streamlit run app.py
```
The app will open at `http://localhost:8501`.

### API (FastAPI)

To run the REST API:
```bash
python -m uvicorn api:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

- **Documentation**: Visit `http://127.0.0.1:8000/docs` for interactive Swagger UI.
- **Chat Endpoint**: POST `http://127.0.0.1:8000/chat` with JSON body `{"text": "your message"}`.

## GitHub Deployment Instructions

To push this code to GitHub securely (ensuring `.env` is ignored):

1.  **Initialize Git** (if not already done):
    ```bash
    git init
    ```

2.  **Add Files**:
    ```bash
    git add .
    ```
    *Check status to ensure .env is NOT added:*
    ```bash
    git status
    ```

3.  **Commit Changes**:
    ```bash
    git commit -m "Initial commit: LangChain + Groq chatbot"
    ```

4.  **Push to GitHub**:
    Create a new repository on GitHub, then follow the instructions to push:
    ```bash
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
    git push -u origin main
    ```
