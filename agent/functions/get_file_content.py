import os

from google.genai import types

from agent.config import FILE_READ_LIMIT
from agent.file_system import NotPermittedDirectory, is_permitted


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns content of a file up to configured limit in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
        },
    ),
)


def get_file_content(working_dir, file_path):
    try:
        if not is_permitted(working_dir, file_path):
            raise NotPermittedDirectory(target=file_path)

        target = os.path.normpath(os.path.join(os.path.abspath(working_dir), file_path))
        if not target:
            raise Exception(f'"{file_path}" is not a directory')

        content = ""
        with open(target, "r") as f:
            content += f.read(FILE_READ_LIMIT)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {FILE_READ_LIMIT} characters]'

        return content

    except Exception as e:
        return f"    Error: {e}"
