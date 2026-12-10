from langchain_groq import ChatGroq
from app.config import settings

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=settings.groq_api_key.get_secret_value(),
    temperature=0
)

try:
    response = llm.invoke("Say hello in one short sentence.")
    print("Groq response:", response.content)

except Exception as error:
    print("Error type:", type(error).__name__)
    print("Error message:", str(error))
