import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from src.llm.schemas import BookInfo
from pydantic import ValidationError

load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
response=client.models.generate_content(model="gemini-2.5-flash",contents="Tell me about the book The Alchemist by Paulo Coelho.",
        config=types.GenerateContentConfig(response_mime_type="application/json",response_schema=BookInfo))

# try:
#     BookInfo.model_validate_json("""
#     {
#         "title": "The Alchemist",
#         "author": "Paulo Coelho",
#         "genre": "Adventure",
#         "publication_year": 1988
#     }
#     """)
# except ValidationError as e:
#     print(e)

print(response.text)

book = BookInfo.model_validate_json(response.text)

print(book)
print(book.title)
print(book.author)