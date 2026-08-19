import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key:
    print("API key is not found")

model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite"
)   
prompt = ChatPromptTemplate(
    [
        ("system", "sen teknik konuları anlatan bir eğitmensin"),
        ("human", "Konu: {topic}"),
    ]
)
messages = prompt.format_messages(
    topic="büyük dil modelleri nedir, 1 cümleyle açıkla"
)

response = model.invoke(messages)
print(response.content)