from dataclasses import dataclass, field
from typing import Optional

from google.genai import Client, types

from agent.functions import run_python_file
from agent.functions import get_files_info
from agent.functions import get_file_content
from agent.functions import write_file
from agent.functions.get_file_content import schema_get_file_content
from agent.functions.get_files_info import schema_get_files_info
from agent.functions.run_python_file import schema_run_python_file
from agent.functions.write_file import schema_write_file


available_functions = types.Tool(
    function_declarations=[
        schema_get_file_content,
        schema_get_files_info,
        schema_run_python_file,
        schema_write_file,
    ],
)


@dataclass
class GeneratedResponse:
    prompt: str
    prompt_token_count: int
    candidates_token_count: int
    text: Optional[str] = None
    function_calls: list[types.FunctionCall] = field(default_factory=list)


class GeminiClient:
    function_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    def __init__(self, api_key: str):
        self._api_key = api_key
        self._client = Client(api_key=api_key)
        self.available_functions = available_functions

    def generate_from_prompt(self, prompt: str, config: str) -> GeneratedResponse:
        messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

        resp = self._client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[self.available_functions], system_instruction=config
            ),
        )
        if resp.usage_metadata is None:
            raise RuntimeError("content generation failure")

        gen_resp = GeneratedResponse(
            prompt,
            resp.usage_metadata.prompt_token_count or 0,
            resp.usage_metadata.candidates_token_count or 0,
        )
        if resp.function_calls is not None:
            gen_resp.function_calls = resp.function_calls
        else:
            gen_resp.text = resp.text

        return gen_resp

    def call_function(self, function_call: types.FunctionCall, verbose=False):
        func_name = function_call.name or ""
        func = self.function_map.get(func_name)
        if not func:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=func_name,
                        response={"error": f"Unknown function: {func_name}"},
                    ),
                ],
            )

        args = dict(function_call.args) if function_call.args else {}
        args["working_dir"] = "./calculator"

        if verbose:
            print(f"Calling function: {func_name}({args})")
        else:
            print(f" - Calling function: {func_name}")

        func_result = func(**args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func_name,
                    response={"result": func_result},
                )
            ],
        )
