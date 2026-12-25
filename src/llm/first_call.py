import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response=client.models.generate_content(model="gemini-2.5-flash",
    contents="Suggest a creative name for a tech startup.",config={"temperature":0.9})

print(type(response))

print(response.text)

usage = response.usage_metadata

print("Input tokens:", usage.prompt_token_count)
print("Output tokens:", usage.candidates_token_count)
print("Total tokens:", usage.total_token_count)