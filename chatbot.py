import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Verify API keys are present (optional check for better error messages)
if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in .env file")
if not os.getenv("LANGCHAIN_API_KEY"):
    raise ValueError("LANGCHAIN_API_KEY not found in .env file")

# Initialize LLM with Groq
llm = ChatGroq(
    temperature=0,
    model_name="llama-3.3-70b-versatile",  # Updated to a supported model
    api_key=os.getenv("GROQ_API_KEY")
)

# Create a prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{input}")
])

# Create a simple chain
chain = prompt | llm | StrOutputParser()

def main():
    print("Chatbot initialized with Groq and LangSmith tracing enabled.")
    print("Type 'exit' to quit.")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        
        try:
            response = chain.invoke({"input": user_input})
            print(f"Bot: {response}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
