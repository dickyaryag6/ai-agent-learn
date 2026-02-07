import os


def write_file(working_directory, file_path, content):
    path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(path, file_path))
    
    if os.path.commonpath([target_file, path]) != path:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    try :
        parent_dir = os.path.dirname(target_file)
        os.makedirs(name=parent_dir, exist_ok=True)
        
        with open(target_file, "w") as f:
            f.write(content)
            
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except:  # noqa: E722
        return "Error: Internal Error"
    
    