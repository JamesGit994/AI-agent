import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, directory))
    if not os.path.commonpath([absolute_path, target_dir]) == absolute_path:
        raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    if not os.path.isdir(target_dir):
        raise Exception(f'Error: "{directory}" is not a directory')
    content_of_dir = os.listdir(target_dir)
    file_size_list = []
    dir_check_list = []
    for path in content_of_dir:
        x = os.path.join(target_dir, path)
        file_size_list.append(os.path.getsize(x))
        dir_check_list.append(os.path.isdir(x))

    output = list(map((lambda x, y, z: f"- {x}: file_size={y}, is_dir={z}"), content_of_dir, file_size_list, dir_check_list))
    return "\n".join(output)

# try:
#     get_files_info("calculator", ".")
# except Exception as e:
#     print(e)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)