import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_code(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    metadata = {}
    if hasattr(response, "usage_metadata"):
        metadata["usage_metadata"] = response.usage_metadata
    if hasattr(response, "response_metadata"):
        metadata["response_metadata"] = response.response_metadata
    if hasattr(response, "prompt_feedback"):
        metadata["prompt_feedback"] = response.prompt_feedback
    return response.text, metadata

if __name__ == "__main__":
    prompt = "Create a simple Python function that prints 'Hello, Mama!'"
    code, metadata = generate_code(prompt)
    print(code)
    print(metadata)