import os
import subprocess

from google.genai import types

from agent.file_system import NotPermittedExecution, is_permitted


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to be passed to the python execution"
                ),
            ),
        },
    ),
)


def run_python_file(working_dir: str, file_path: str, args=None):
    try:
        if not is_permitted(working_dir, file_path):
            raise NotPermittedExecution(file_path=file_path)

        target = os.path.normpath(os.path.join(os.path.abspath(working_dir), file_path))
        if not os.path.isfile(target):
            raise Exception(
                f'Error: "{file_path}" does not exist or is not a regular file'
            )

        if not file_path.endswith(".py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')

        command = ["python", target]
        if args is not None:
            command.extend(args)

        result = subprocess.run(
            command, cwd=working_dir, capture_output=True, text=True, timeout=30
        )
        end_message = []
        if result.returncode != 0:
            end_message.append(f"Process exited with code {result.returncode}")

        if result.stderr:
            end_message.append(f"STDERR: {result.stderr}")

        if result.stdout:
            end_message.append(f"STDOUT: {result.stdout}")

        if not result.stderr and not result.stdout:
            end_message.append(f"No output produced")

        return "\n".join(end_message)

    except Exception as e:
        return f"Error: executing Python file: {e}"
