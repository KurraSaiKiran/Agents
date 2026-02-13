from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from chatbot import chain, load_dotenv
import uvicorn
import os

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="LangChain + Groq Chatbot API",
    description="A simple API for the LangChain + Groq chatbot.",
    version="1.0.0"
)

# Define request model
class ChatRequest(BaseModel):
    text: str

# Define response model
class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the LangChain + Groq Chatbot API. Go to /docs for documentation."}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Invoke the chain with the user's input
        response_text = chain.invoke({"input": request.text})
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
