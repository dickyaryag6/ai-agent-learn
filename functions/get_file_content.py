import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    
    path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(path, file_path))
    
    if os.path.commonpath([target_file, path]) != path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    print("target_file : ", target_file)
    
    file_content_string = ""
    try:
        with open(target_file, "r") as f:
            file_content_string += f.read(MAX_CHARS)
        
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    except:  # noqa: E722
        return 'Error: Internal Error'

    return file_content_string