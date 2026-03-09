import os
from os import path

from google.genai import types

from .validation import validate_path


def get_file_content(working_directory, file_path):
    try:
        target_file, invalid_err = validate_path(working_directory, file_path)
        if invalid_err:
            return invalid_err
        if not path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        content = ""
        file_max_chars = (
            os.environ.get("FILE_MAX_CHARS")
            if os.environ.get("FILE_MAX_CHARS") is not None
            else 10000
        )
        with open(target_file, "r") as file:
            content = file.read(int(file_max_chars))
            # test if the file was truncated, i.e. has any remaining characters
            if file.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {file_max_chars} characters]'
                )

        return content
    except Exception as err:
        return f"Error: {err}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns file content from the given path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
