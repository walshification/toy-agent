import os


def get_files_info(working_directory, directory="."):
    dir_name = "current" if directory == "." else f"'{directory}'"
    entries = [f"Result for {dir_name} directory:"]
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))

        if not os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir:
            raise Exception(
                f'Cannot list "{directory}" as it is outside the permitted working directory'
            )

        if not os.path.isdir(target_dir):
            raise Exception(f'"{directory}" is not a directory')

        for entry in os.listdir(target_dir):
            if entry == "__pycache__":
                continue

            size = os.path.getsize(os.path.join(target_dir, entry))
            is_dir = os.path.isdir(os.path.join(target_dir, entry))
            entries.append(f"  - {entry}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(entries)

    except Exception as e:
        entries.append(f"    Error: {e}")
        return "\n".join(entries)
