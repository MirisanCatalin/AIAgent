import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = 'gemini-2.0-flash-001'

def main():
    load_dotenv()
    
    args = [arg for arg in sys.argv[1:]]

    if not args:
        print("AI Code Assistant")
        print("Example usage: python main.py 'Write a Python function that reverses a string'")
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    response = client.models.generate_content(
        model=MODEL,
        contents=messages,
    )

    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count

    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")

if __name__ == "__main__":
    main()
