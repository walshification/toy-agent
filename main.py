import argparse
import os

from dotenv import load_dotenv
from google.genai import Client, types


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")


def main(prompt, verbose):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("gemini api key is required!")

    client = Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
    )
    if resp.usage_metadata is None:
        raise RuntimeError("content generation failure")

    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")

    print("Response:", resp.text)


if __name__ == "__main__":
    args = parser.parse_args()
    main(prompt=args.user_prompt, verbose=args.verbose)
