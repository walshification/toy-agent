import os

from agent.file_system import is_permitted


def get_files_info(working_dir, directory="."):
    dir_name = "current" if directory == "." else f"'{directory}'"
    entries = [f"Result for {dir_name} directory:"]
    try:
        is_permitted(working_dir, directory)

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
