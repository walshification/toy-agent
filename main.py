import argparse
import os

from dotenv import load_dotenv

from agent.clients import GeminiClient, GeneratedResponse
from agent.prompts import system_prompt


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")


def log_response(resp: GeneratedResponse, verbose: bool) -> None:
    if verbose:
        print(f"User prompt: {resp.prompt}")
        print(f"Prompt tokens: {resp.prompt_token_count}")
        print(f"Response tokens: {resp.candidates_token_count}")

    if not resp.function_calls:
        print("Response:", resp.text)
        return

    for function_call in resp.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")


def main(prompt: str, verbose: bool):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("gemini api key is required!")

    client = GeminiClient(api_key=api_key)
    # resp = client.generate_from_prompt(prompt)
    resp = client.generate_from_prompt(prompt=prompt, config=system_prompt)

    log_response(resp, verbose)


if __name__ == "__main__":
    args = parser.parse_args()
    main(prompt=args.user_prompt, verbose=args.verbose)
