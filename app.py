import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

prompt = PromptTemplate(
    input_variables=["question"],
    template="""You are a helpful Python Doubt Solver.
Explain Python concepts in a simple and beginner-friendly way.

Question: {question}

Answer:"""
)

question = input("Ask your Python doubt: ")

try:
    final_prompt = prompt.format(question=question)
    response = llm.invoke(final_prompt)
    
    if isinstance(response.content, list):
        answer = response.content[0]["text"]
    else:
        answer = response.content
    
    print("\nChatbot:", answer)

except Exception as e:
    print("\nError:", e)