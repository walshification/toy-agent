import os

from dotenv import load_dotenv
from google import genai


PROMPT = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."


def main(prompt=PROMPT):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("gemini api key is required!")

    client = genai.Client(api_key=api_key)
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    if resp.usage_metadata is None:
        raise RuntimeError("content generation failure")

    print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
    print("Response:", resp.text)


if __name__ == "__main__":
    main()
