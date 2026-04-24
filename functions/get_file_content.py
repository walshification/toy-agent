import os

from config import FILE_READ_LIMIT


def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if not os.path.commonpath([abs_working_dir, target]) == abs_working_dir:
            raise Exception(
                f'Cannot list "{file_path}" as it is outside the permitted working directory'
            )

        if not os.path.isfile(target):
            raise Exception(f'"{file_path}" is not a directory')

        content = ""
        with open(target, "r") as f:
            content += f.read(FILE_READ_LIMIT)

            if f.read(1):
                content += f'[...File "{file_path}" truncated at {FILE_READ_LIMIT} characters]'

        return content

    except Exception as e:
        return f"    Error: {e}"
