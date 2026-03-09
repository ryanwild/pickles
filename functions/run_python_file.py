import subprocess
from os import path

from google.genai import types

from .validation import validate_path


def run_python_file(working_directory, file_path, args=None):
    try:
        valid_path, invalid_err = validate_path(working_directory, file_path)
        if invalid_err:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if valid_path and not path.isfile(valid_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if valid_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", valid_path]
        if args:
            command.extend(args)
        complted_process = subprocess.run(
            command, timeout=30, capture_output=True, text=True
        )
        result = ""
        if complted_process.returncode > 0:
            result += f"Process exited with code {complted_process.returncode}"
        if len(complted_process.stdout) == 0 and len(complted_process.stderr) == 0:
            result += "No output produced"
        else:
            result += f"STDOUT:\n{complted_process.stdout}\nSTDERR:\n{complted_process.stderr}"
        result += f"\nexit code: {complted_process.returncode}/n"

        return result

    except Exception as err:
        return f"Error: executing Python file: {err}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file and captures stdout, stdin and exit code",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory (default is the working directory itself)",
            ),
            "args=[]": types.Schema(
                type=types.Type.STRING,
                description="Optional arguements to pass to the file",
            ),
        },
    ),
)
