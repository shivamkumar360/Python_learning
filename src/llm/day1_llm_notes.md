# Day 2 – Introduction to LLM APIs and First Gemini API Call

**Date:** 25 December 2026  
**Topic:** LLM API Fundamentals, Gemini SDK, Token Usage, Temperature and Structured Output

---

# 1. What is an API?

API stands for **Application Programming Interface**.

An API is an interface that allows two different software applications to communicate with each other.

### Real-world analogy: Restaurant

Imagine visiting a restaurant:

- Customer: You
- Kitchen: The system preparing your food
- Waiter: API

You don't enter the kitchen yourself. You communicate through the waiter, who takes your order and brings back your food.

Similarly, an API acts as an intermediary that allows one software application to request services or data from another.

### Example

Suppose we want our Python application to ask an AI model:

"Explain neural networks."

Our Python application sends a request to the AI provider's server through its API. The server processes the request and returns the generated response.

### Why do we need APIs?

- To communicate with external services.
- To access functionality provided by other applications.
- To integrate third-party services into our own applications.
- To avoid implementing everything ourselves.

---

# 2. What is an LLM API?

An LLM API allows our applications to communicate with Large Language Models hosted by providers such as Google, OpenAI and Anthropic.

For example, our Python application can:

1. Send a prompt to Gemini.
2. Gemini processes the prompt.
3. Gemini generates a response.
4. The response is returned to our Python application.

**Important:** The AI model doesn't need to run on our laptop. It can run on the provider's remote servers.

---

# 3. What is an API Key?

An API key is a secret credential used to authenticate API requests.

It identifies the API project or account associated with a request and allows the provider to apply the relevant permissions, quotas and billing.

### Why is an API key required?

Without authentication, providers would have difficulty controlling and attributing API usage.

### Important precautions

- Never share your API key publicly.
- Never upload it to GitHub.
- Never hardcode it directly into source code.
- Store it in environment variables or a `.env` file.

### Is an API key paid?

The API key itself is not paid.

The API usage may be paid depending on the provider, model and pricing tier.

---

# 4. Difference Between ChatGPT/Gemini Apps and APIs

An AI application and an AI API are two different ways of accessing AI models.

| AI application | AI API |
|---|---|
| Ready-made interface | Interface for developers |
| Used directly by people | Used by programs |
| Provider manages interaction | Developer controls interaction |
| Has its own usage limits | Has separate API quotas and billing |

For example, a developer can build a chatbot using Gemini API and allow thousands of users to interact with it.

The developer's API project is responsible for the usage generated through its API key.

### Why do API providers charge?

Running LLMs requires substantial computing resources:

- GPUs and specialized AI hardware.
- Electricity and data centres.
- Networking infrastructure.
- Model-serving infrastructure.
- Engineering and maintenance.

API providers often charge according to input and output token consumption.

### Free API tiers

Some providers, including Google, offer free API usage allowances with restrictions.

Google AI Studio provides access to Gemini API free-tier usage for eligible models, subject to quotas and usage policies.

Free API access is separate from a ChatGPT subscription.

---

# 5. What is an SDK?

SDK stands for **Software Development Kit**.

An SDK is a collection of libraries, tools and utilities that makes it easier to interact with a particular platform or service.

Google provides an official Python SDK called `google-genai` for communicating with Gemini.

### Why do we use an SDK?

We can communicate with an API without an SDK, but we would have to handle many details manually.

For example, using the `requests` library, we would need to:

- Construct HTTP requests.
- Specify the API endpoint.
- Add authentication headers.
- Format request data as JSON.
- Send the request.
- Parse the response.
- Handle errors.

The SDK simplifies many of these operations.

### SDK vs API

| API | SDK |
|---|---|
| Defines the communication interface | Provides tools to use the interface |
| Specifies how requests and responses work | Simplifies implementation |
| Can be accessed directly through HTTP | Often uses HTTP internally |

**Important:** An SDK does not contain the AI model itself. It helps our application communicate with the provider's servers.

---

# 6. HTTP Requests

HTTP stands for **Hypertext Transfer Protocol**.

It is a protocol that defines how clients and servers communicate over the internet.

For example, when our Python application sends a request to Gemini, it uses HTTP communication.

### Using Python requests

We can send HTTP requests using Python's `requests` library.

Example:

```python
import requests

url = "https://example.com/api"

response = requests.get(url)

print(response.status_code)
print(response.text)
```

Explanation:

- `requests.get()` sends an HTTP GET request.
- `response` stores the server's response.
- `response.status_code` gives the HTTP status code.
- `response.text` contains the response body as text.

We could also communicate with Gemini manually using HTTP POST requests.

However, the `google-genai` SDK makes this easier.

---

# 7. Setting Up Gemini API in Python

We used Google AI Studio to create a Gemini API key.

### Step 1: Generate an API key

Visit:

https://aistudio.google.com/

Sign in using a Google account and create an API key.

### Step 2: Install the Gemini SDK

Inside the project's virtual environment:

```bash
pip install google-genai
```

We installed version 3.12.0 during this session.

### Step 3: Store the API key

Add the following to the project's `.env` file:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never commit this file to GitHub.

Make sure `.env` is included in `.gitignore`.

### Step 4: Load environment variables

We use the `python-dotenv` package:

```python
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
```

Explanation:

- `load_dotenv()` loads variables from the `.env` file.
- `os.getenv()` retrieves the value of an environment variable.

---

# 8. Understanding the Gemini Client

We import the SDK:

```python
from google import genai
```

Then create a client:

```python
client = genai.Client(
    api_key=api_key
)
```

### What is a client?

A client is an object provided by the SDK that acts as our interface for communicating with the API.

It is not the AI model itself and it is not the API key.

It helps us interact with the remote Gemini service.

### Important terminology

- `google`: Python package namespace.
- `genai`: Module provided by Google's SDK.
- `Client`: Class provided by the SDK.
- `client`: Object created from that class.

---

# 9. First Gemini API Call

We created the following program in:

`src/llm/first_call.py`

```python
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain neural networks in simple terms."
)

print(response.text)
```

### Understanding the API call

```python
client.models.generate_content()
```

This method sends a content-generation request to Gemini.

It accepts important parameters:

**model**

Specifies which Gemini model should process the request.

**contents**

Contains the prompt or input we want to send to the model.

**response**

Stores the response returned by Gemini.

**response.text**

Extracts the generated text from the response object.

### Running the program

From the project root:

```bash
python -m src.llm.first_call
```

---

# 10. What is the `-m` Flag in Python?

The `-m` flag tells Python to execute a module using its module/package system.

For example:

```bash
python -m src.llm.first_call
```

Python interprets this as:

- `src` → Package
- `llm` → Subpackage
- `first_call` → Module

### Difference between running a file and a module

Direct execution:

```bash
python src/llm/first_call.py
```

Module execution:

```bash
python -m src.llm.first_call
```

Using `-m` from the project root helps Python resolve imports relative to the project root.

**Important:** When using `-m`, don't include the `.py` extension.

Incorrect:

```bash
python -m src.llm.first_call.py
```

Correct:

```bash
python -m src.llm.first_call
```

---

# 11. Understanding the Response Object

The method:

```python
response = client.models.generate_content(...)
```

returns a response object.

We checked its type:

```python
print(type(response))
```

Output:

```text
<class 'google.genai.types.GenerateContentResponse'>
```

This tells us that Gemini returned an object of the `GenerateContentResponse` class.

An object can contain multiple attributes.

Some useful response attributes include:

- `response.text` – Generated text.
- `response.usage_metadata` – Token usage information.
- `response.candidates` – Generated response candidates.
- `response.model_version` – Model version information.

### Why use `response.text`?

```python
print(response.text)
```

This accesses the `text` attribute of the response object and prints the generated answer.

Whereas:

```python
print(response)
```

Prints the representation of the response object, which may include additional information.

---

# 12. What are Tokens?

LLMs don't process text exactly as humans read it.

They first divide text into smaller units called **tokens**.

A token can represent:

- A complete word.
- Part of a word.
- Punctuation.
- Other text units.

For example:

`programming`

may be split into multiple tokens depending on the model's tokenizer.

### Why are tokens important?

Token usage is important because:

- Models have context-window limits.
- API usage is commonly measured in tokens.
- API pricing often depends on input and output tokens.
- Token counts help us understand and optimize usage.

### Types of tokens

**Input tokens**

Tokens sent to the model.

They include the prompt and other input content.

**Output tokens**

Tokens generated by the model.

They represent the generated response.

### Total tokens

Total token consumption is generally the sum of input and output tokens.

```text
Total tokens = Input tokens + Output tokens
```

### Inspecting token usage

We used:

```python
usage = response.usage_metadata

print("Input tokens:", usage.prompt_token_count)

print("Output tokens:", usage.candidates_token_count)

print("Total tokens:", usage.total_token_count)
```

### Example from our experiment

| Metric | Value |
|---|---:|
| Input tokens | 8 |
| Output tokens | 687 |
| Total tokens | 695 |

Therefore:

`8 + 687 = 695`

---

# 13. What is Temperature?

Temperature is a generation parameter that influences the randomness of an LLM's output.

It affects how the model selects its next token.

### Low temperature

Example:

```python
temperature = 0.1
```

- More predictable output.
- More concentrated toward likely token choices.
- Generally more consistent responses.

### High temperature

Example:

```python
temperature = 0.9
```

- Allows more variation in token selection.
- Generally produces more diverse responses.
- Can produce less predictable answers.

### Example

Prompt:

"Suggest a creative name for a technology startup."

At low temperature, the model tends to favour more predictable choices.

At high temperature, it may explore more varied naming possibilities.

### Setting temperature in Gemini

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Suggest a creative name for a tech startup.",
    config={
        "temperature": 0.1
    }
)
```

We can change the temperature to `0.9` and compare the results.

**Important:** Temperature influences randomness; it doesn't guarantee a particular response. Different outputs can also occur at the same temperature.

---

# 14. What is Structured Output?

Normally, an LLM returns ordinary text.

For example:

"The Alchemist is a novel written by Paulo Coelho and published in 1988."

This is easy for humans to understand, but extracting individual fields programmatically is inconvenient.

Instead, we can ask the model to return structured JSON.

Example:

```json
{
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Adventure",
    "publication_year": 1988
}
```

### Why structured output?

- Data is organized into fields.
- Python can access individual values.
- Easier integration with databases.
- Easier validation.
- Useful when building AI-powered applications.

---

# 15. Using Pydantic for Structured Output

We already used Pydantic in our FastAPI Books API project.

Pydantic allows us to define data structures and validate data against them.

We created:

`src/llm/schemas.py`

```python
from pydantic import BaseModel

class BookInfo(BaseModel):
    title: str
    author: str
    genre: str
    publication_year: int
```

This defines the expected structure of our book information.

### Understanding the fields

- `title: str` → Title must be a string.
- `author: str` → Author must be a string.
- `genre: str` → Genre must be a string.
- `publication_year: int` → Publication year must be an integer.

---

# 16. Asking Gemini to Generate Structured JSON

We created:

`src/llm/structured_output.py`

```python
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from src.llm.schemas import BookInfo

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Tell me about the book The Alchemist by Paulo Coelho.",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=BookInfo
    )
)

print(response.text)

book = BookInfo.model_validate_json(response.text)

print(book)
print(book.title)
print(book.author)
```

### Understanding important parameters

**response_mime_type**

```python
response_mime_type="application/json"
```

Specifies that we want the response in JSON format.

**response_schema**

```python
response_schema=BookInfo
```

Provides Gemini with the expected output structure.

The SDK uses the Pydantic model as a schema to guide structured generation.

Gemini then generates JSON following that structure.

---

# 17. Understanding Pydantic Validation

We used:

```python
book = BookInfo.model_validate_json(response.text)
```

This performs two important operations:

1. Parses the JSON string.
2. Validates the resulting data against the `BookInfo` model.

If the data is valid, Pydantic creates a Python object.

We can then access its attributes:

```python
print(book.title)
print(book.author)
```

Output:

```text
The Alchemist
Paulo Coelho
```

### Structured generation vs validation

These are two different operations.

| Structured generation | Pydantic validation |
|---|---|
| Guides the model to produce the required format | Checks the actual returned data |
| Uses `response_schema` | Uses `model_validate_json()` |
| Happens during generation | Happens after receiving the response |

**Important:** Structured output guarantees a requested format, not factual correctness. For example, a generated book rating may be structurally valid but factually unverified.

---

# 18. Required Fields and Validation Errors

We added another field to our model:

```python
class BookInfo(BaseModel):
    title: str
    author: str
    genre: str
    publication_year: int
    rating: float
```

Gemini generated a response containing:

```json
{
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Adventure",
    "publication_year": 1988,
    "rating": 4.7
}
```

This demonstrated how changing the response schema influences the generated output.

### Testing Pydantic independently

We deliberately omitted the rating field:

```python
from pydantic import ValidationError

try:
    BookInfo.model_validate_json("""
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "genre": "Adventure",
        "publication_year": 1988
    }
    """)
except ValidationError as e:
    print(e)
```

Since `rating` is a required field, Pydantic raises a validation error.

Why?

Because we didn't provide a default value for `rating`.

**Conclusion:** Even when an LLM generates structured output, our application should independently validate the returned data before using it.

---

# 19. Complete Architecture of Our First LLM API Call

The complete flow is:

1. Python application starts.
2. `.env` is loaded.
3. API key is retrieved.
4. Gemini client is initialized.
5. A prompt is sent through the SDK.
6. Gemini processes the request.
7. The API returns a response object.
8. We extract generated content.
9. We inspect token usage.
10. We parse and validate structured JSON using Pydantic.
11. We use the validated Python object in our application.

### Flow diagram

Python Application  
↓  
Load API Key from `.env`  
↓  
Initialize Gemini Client  
↓  
Send Prompt through Gemini SDK  
↓  
Gemini API  
↓  
LLM Generates Response  
↓  
Receive Response Object  
↓  
Extract JSON  
↓  
Pydantic Validation  
↓  
Validated Python Object

---

# 20. Important Terms – Quick Revision

| Term | Meaning |
|---|---|
| API | Interface for communication between software systems |
| API Key | Secret credential used for API authentication |
| SDK | Tools and libraries that simplify API integration |
| HTTP | Protocol used for client-server communication |
| Client | Object used to interact with an API |
| Prompt | Input or instruction sent to an LLM |
| Token | Unit into which text is divided for model processing |
| Input Tokens | Tokens sent to the model |
| Output Tokens | Tokens generated by the model |
| Temperature | Parameter influencing generation randomness |
| JSON | Structured data-interchange format |
| Pydantic | Python library for data parsing and validation |
| Schema | Definition of the expected data structure |
| Response Object | Object containing the API's returned information |

---

# 21. Practical Work Completed

- [x] Created Gemini API key using Google AI Studio.
- [x] Installed `google-genai`.
- [x] Stored API key in `.env`.
- [x] Initialized Gemini client.
- [x] Made the first Gemini API call.
- [x] Inspected the response object.
- [x] Extracted generated text.
- [x] Measured input and output tokens.
- [x] Experimented with temperature.
- [x] Created a Pydantic schema.
- [x] Generated structured JSON.
- [x] Validated JSON using Pydantic.
- [x] Tested missing-field validation errors.

**Final takeaway:** We learned how a Python application communicates with an externally hosted LLM, receives its response, and converts AI-generated structured data into a validated Python object.

**Next topics to learn:**
1. System prompts vs user prompts.
2. Conversation history and multi-turn conversations.
3. Error handling, retries and rate limits.
4. Tool/function calling.
5. Building a practical LLM-powered application.
