import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path,  args=None):
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))
    if not file_path_abs.startswith(working_dir_abs):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path_abs):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path_abs.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    try:
        final_args = ["python", file_path_abs]
        if args:
            final_args.extend(args)
        output = subprocess.run(
            final_args,
            cwd=working_dir_abs,
            timeout=30,
            capture_output=True
        )
        final_string =  f"""
STDOUT: {output.stdout}
STDERR: {output.stderr}
"""
        if output.stdout ==  "" and output.stderr == "":
            final_string = "No output produced.\n"
        if output.returncode != 0:
            final_string += f"Process failed with exit code {output.returncode}\n"
        return final_string

    except Exception as e:
        return f"Error: executing Python file: {e}"
    #command = ["python", file_path_abs]


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file eith python 3 interpreter. accepts additional CLI args as on optional array.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, frelative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings to be used as the CLI args for the python file.",
                items = types.Schema(
                    type=types.Type.STRING,
                )
            ),
        },
    ),
)
