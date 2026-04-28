import os

from agent.file_system import NotPermittedDirectory, is_permitted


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
