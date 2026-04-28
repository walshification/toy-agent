import os


class NotPermittedDirectory(Exception):
    def __init__(self, target: str):
        super().__init__(
            f'Cannot list "{target}" as it is outside the permitted working directory'
        )


class NotPermittedExecution(Exception):
    def __init__(self, file_path: str):
        super().__init__(
            f'Cannot execute "{file_path}" as it is outside the permitted working directory'
        )


def is_permitted(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    target = os.path.normpath(os.path.join(abs_working_dir, file_path))
    return os.path.commonpath([abs_working_dir, target]) == abs_working_dir
