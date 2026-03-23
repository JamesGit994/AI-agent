import os
from google.genai import types

def get_file_content(working_directory, file_path):
    absolute_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    if not os.path.commonpath([absolute_path, target_file]) == absolute_path:
        raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
    if not os.path.isfile(target_file):
        raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
    
    MAX_CHARS = 10000

    with open(target_file, "r") as f:
        file_content_string = f.read(MAX_CHARS)
        if f.read(1):
            file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'



    return file_content_string

# try:
#     get_file_content("calculator", "lorem.txt")
# except Exception as e:
#     print(e)

MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)