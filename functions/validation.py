from os import path


def validate_path(working_directory, target):
    err_message = None
    try:
        abs_working_directory = path.abspath(working_directory)
        target_path = path.normpath(path.join(abs_working_directory, target))
        is_valid_target = (
            path.commonpath([abs_working_directory, target_path])
            == abs_working_directory
        )
        if not is_valid_target:
            error_message_operation = "list" if path.isdir(target_path) else "read"
            err_message = f'Error: Cannot {error_message_operation} "{target_path}" as it is outside the permitted working directory'

        if is_valid_target:
            return target_path, None

    except Exception as err:
        err_message = f"Error: {err}"

    return None, err_message
