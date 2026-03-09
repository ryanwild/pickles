import os
from os import path

from google.genai import types

from .validation import validate_path


def write_file(working_directory, file_path, content):
    try:
        valid_file, invalid_err = validate_path(working_directory, file_path)
        if invalid_err:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if valid_file and path.isdir(valid_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(path.dirname(valid_file), exist_ok=True)
        with open(valid_file, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as err:
        raise err
        return f"Error: {err}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes a file content to disk at the given file path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The file content to be written",
            ),
        },
    ),
)
