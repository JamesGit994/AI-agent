import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    if not os.path.commonpath([absolute_path, target_file]) == absolute_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_file]
    if args != None:
        command.extend(args)
   
    try:
        result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)

        output_string = []
        if result.returncode != 0:
            output_string.append(f"Process exited eith code {result.returncode}")
        if result.stderr == None and result.stdout == None:
            output_string.append("No output produced")
        else:
            output_string.append(f"STDOUT: {result.stdout}")
            output_string.append(f"STDERR: {result.stderr}")
        return "\n".join(output_string)
    except Exception as e:
        print(f"Error: executing Python file: {e}")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)