import os
from google.genai import types

def write_file(working_directory, file_path, content):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    if not os.path.commonpath([absolute_path, target_file]) == absolute_path:
        raise Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
    if os.path.isdir(target_file):
        raise Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
   
    parent = os.path.dirname(target_file)
    os.makedirs(parent, exist_ok=True)
    with open(target_file, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text content to a specified file within the working directory (overwriting if the file exists)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)