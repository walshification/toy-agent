
from dataclasses import dataclass

from google.genai import Client, types


@dataclass
class GeneratedResponse:
    prompt: str
    prompt_token_count: int
    candidates_token_count: int
    text: str


class GeminiClient:
    def __init__(self, api_key: str):
        self._api_key = api_key
        self._client = Client(api_key=api_key)

    def generate_from_prompt(self, prompt: str, config: str) -> GeneratedResponse:
        messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

        resp = self._client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=config,
                temperature=0,
            ),
        )
        if resp.usage_metadata is None or resp.text is None:
            raise RuntimeError("content generation failure")

        return GeneratedResponse(
            prompt,
            resp.usage_metadata.prompt_token_count or 0,
            resp.usage_metadata.candidates_token_count or 0,
            resp.text,
        )
