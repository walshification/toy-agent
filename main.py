import argparse
import os
import sys

from dotenv import load_dotenv
from google.genai import types

from agent.clients import GeminiClient
from agent.prompts import system_prompt


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")


def main(prompt: str, verbose: bool):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("gemini api key is required!")

    for _ in range(20):
        client = GeminiClient(api_key=api_key, verbose=verbose)
        resp = client.generate_from_prompt(prompt=prompt, config=system_prompt)

        if verbose:
            print(f"User prompt: {resp.prompt}")
            print(f"Prompt tokens: {resp.prompt_token_count}")
            print(f"Response tokens: {resp.candidates_token_count}")

        if not resp.function_responses:
            break

        if verbose:
            for response in resp.function_responses:
                print(f"-> {response})")

    if resp.function_responses:
        print("Exhausted iterations before an answer was found.")
        sys.exit(1)

    print("Response:", resp.text)


if __name__ == "__main__":
    args = parser.parse_args()
    main(prompt=args.user_prompt, verbose=args.verbose)
