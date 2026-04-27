import os


class NotPermittedDirectory(Exception):
    def __init__(self, file_path: str):
        super().__init__(
            f'Cannot list "{file_path}" as it is outside the permitted working directory'
        )


def is_permitted(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    target = os.path.normpath(os.path.join(abs_working_dir, file_path))
    if not os.path.commonpath([abs_working_dir, target]) == abs_working_dir:
        raise NotPermittedDirectory(file_path)

    return True
