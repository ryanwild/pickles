from google.genai import types

from .get_file_content import schema_get_file_content, get_file_content
from .get_files_info import schema_get_files_info, get_files_info
from .run_python_file import schema_run_python_file, run_python_file
from .write_file_content import schema_write_file, write_file

function_tools = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ],
)


def function_lookup(function_name):
    function_lookup_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }
    return function_lookup_map[function_name]
