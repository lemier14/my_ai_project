import os

from config import *

from google import genai

from google.genai import types

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    content_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, content_dir])
    if valid_target_dir != working_dir_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(content_dir):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(content_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)

    # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string

    except Exception as e:
        return f'Error: {str(e)}'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files contents and outputs the content in to strings",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)
