import os

from google.genai import types

from agent.file_system import NotPermittedDirectory, is_permitted


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_files_info(working_dir, directory="."):
    dir_name = "current" if directory == "." else f"'{directory}'"
    entries = [f"Result for {dir_name} directory:"]
    try:
        if not is_permitted(working_dir, directory):
            raise NotPermittedDirectory(target=directory)

        target = os.path.normpath(os.path.join(os.path.abspath(working_dir), directory))
        if not os.path.isdir(target):
            raise Exception(f'"{directory}" is not a directory')

        for entry in os.listdir(target):
            if entry == "__pycache__":
                continue

            size = os.path.getsize(os.path.join(target, entry))
            is_dir = os.path.isdir(os.path.join(target, entry))
            entries.append(f"  - {entry}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(entries)

    except Exception as e:
        entries.append(f"    Error: {e}")
        return "\n".join(entries)
