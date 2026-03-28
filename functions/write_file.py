import os

from google import genai

from google.genai import types

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir])
    if valid_target_dir != working_dir_abs:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(target_dir):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        # Get the directory name from the file path
        directory = os.path.dirname(target_dir)
        
        # If a directory is specified (i.e., not an empty string), create it
        if directory:
            # Use os.makedirs with exist_ok=True to create missing directories.
            # It does nothing if the directories already exist.
            os.makedirs(directory, exist_ok=True)
            
        # Open the file in write mode ("w") and overwrite its contents
        with open(target_dir, "w") as f:
            f.write(content)
            
        # If everything succeeds, return the success message
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except OSError as e:
        # Catch any errors raised by the standard library functions (like permission errors)
        # and return a descriptive error message.
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the permitted working directory, creating directories if needed and overwriting existing files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write into the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
