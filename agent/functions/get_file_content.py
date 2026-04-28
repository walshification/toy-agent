import os

from agent.config import FILE_READ_LIMIT
from agent.file_system import NotPermittedDirectory, is_permitted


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
