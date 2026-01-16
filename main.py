import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Access the usage metadata

try:
    # The client automatically picks up the API key from the environment variable
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="kensAi")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # Now we can access `args.user_prompt`
    #prompt="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.prompt"
    #prompt="Why are episodes 7-9 so much worse than 1-6? Use one paragraph."
    
    prompt = "What is the meaning of life?"
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages 
    )

    # Access the usage metadata from the response
    if response.usage_metadata:
        usage = response.usage_metadata
        if args.verbose:
            print(f"User prompt: {prompt}\n")
            print(f"Prompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")
            print(f"Total Token Count: {usage.total_token_count}")
        
        else:
            print("Usage metadata not available in the response.")

    print("\n--- Model Response ---")
    print(response.text)    

except Exception as e:
    print(f"\nCaught exception: {e}")


def main():
    pass
    #print("Hello from kensAi!")


if __name__ == "__main__":
    main()
