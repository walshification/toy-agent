import os

from google.genai import types

from agent.file_system import NotPermittedDirectory, is_permitted


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="String content to be written to the target file",
            ),
        },
    ),
)


def write_file(working_dir, file_path, content):
    entries = []
    try:
        if not is_permitted(working_dir, file_path):
            raise NotPermittedDirectory(target=file_path)

        abs_working_dir = os.path.abspath(working_dir)
        target = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.isdir(target):
            raise Exception(f'Cannot write to "{file_path}" as it is not a directory')

        # ensure directory structure exists
        os.makedirs(abs_working_dir, exist_ok=True)

        with open(target, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        entries.append(f"Error: {e}")
        return "\n".join(entries)
