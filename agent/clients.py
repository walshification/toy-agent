from dataclasses import dataclass, field
from typing import Any, Optional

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
    function_responses: list[dict[str, Any]] = field(default_factory=list)


class GeminiClient:
    function_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    def __init__(self, api_key: str, verbose: bool = False):
        self._api_key = api_key
        self._client = Client(api_key=api_key)
        self.available_functions = available_functions
        self.verbose = verbose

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

        messages.extend(
            candidate.content
            for candidate in (resp.candidates or [])
            if candidate.content
        )

        function_results: list[types.Part] = []
        for function_call in (resp.function_calls or []):
            function_call_result = self.call_function(function_call=function_call)
            if (
                not function_call_result.parts
                or not function_call_result.parts[0].function_response
                or not function_call_result.parts[0].function_response.response
            ):
                raise RuntimeError("Empty response from calling function")

            function_results.append(function_call_result.parts[0])

        messages.append(types.Content(role="user", parts=function_results))

        return GeneratedResponse(
            prompt=prompt,
            prompt_token_count=resp.usage_metadata.prompt_token_count or 0,
            candidates_token_count=resp.usage_metadata.candidates_token_count or 0,
            text=resp.text if resp.function_calls is None else None,
            function_responses=[
                func_part.function_response.response
                for func_part in function_results
                if func_part.function_response and func_part.function_response.response
            ],
        )

    def call_function(self, function_call: types.FunctionCall):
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

        if self.verbose:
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
