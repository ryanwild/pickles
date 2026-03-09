import os
from os import path

from google.genai import types

from .validation import validate_path


def get_files_info(working_directory, directory="."):
    try:
        target_directory, invalid_err = validate_path(working_directory, directory)
        if invalid_err:
            return "error: asdfasdfasdfasdfas"
        if not path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        list_dir = os.listdir(target_directory)
        result = ""
        for filename in list_dir:
            subpath = path.normpath(path.join(target_directory, filename))
            is_dir_flag = path.isdir(subpath)
            file_size = path.getsize(subpath)
            result += (
                f" - {filename}: file_size={file_size} bytes, is_dir={is_dir_flag}"
            )
        return result
    except Exception as err:
        return f"Error: {err}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from (default is the working directory)",
            ),
        },
    ),
)
