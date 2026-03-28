import os

from google import genai

from google.genai import types

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) 
    if valid_target_dir != working_dir_abs:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory.'


    output_lines = []
    # Get the list of all items in the directory
    for name in os.listdir(target_dir):
        full_path = os.path.join(target_dir, name)
        is_dir = os.path.isdir(full_path)
        try:
            # Get file size using os.path.getsize
            file_size = os.path.getsize(full_path)
        except OSError:
            return f'Error: {full_path} not a file'

        # Format the information into the required string format
        line = f"- {name}: file_size={file_size} bytes, is_dir={is_dir}"
        output_lines.append(line)

    # Join all lines into a single string with newlines
    return "\n".join(output_lines)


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
