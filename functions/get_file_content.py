import os
from google.genai import types

from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))
    if not file_path_abs.startswith(working_dir_abs):
        return f'Error: "{file_path}" is not in the working dir'
    if not os.path.isfile(file_path_abs):
        return f'Error: "{file_path}" is not a file'

    file_content_string = ""
    try:
        with open(file_path_abs, 'r') as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) >= MAX_CHARS:
                file_content_string += (f'[...File "{file_path}" truncated at 10000 characters]')
        return file_content_string
    except Exception as e:
        return f"Exception reading file: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of the given file as a string, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file, from the working directory.",
            ),
        },
    ),
)
