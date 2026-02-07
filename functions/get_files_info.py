import os

def get_files_info(working_directory, directory="."):
    
    path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(path, directory))
    
    if directory == "." :
        target_dir = path
   
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    if os.path.commonpath([target_dir, path]) != path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    result = ''
    
    for item_name in os.listdir(target_dir):
        file_size = os.path.getsize(os.path.normpath(os.path.join(target_dir, item_name)))
        is_dir = not os.path.isfile(os.path.normpath(os.path.join(target_dir, item_name)))
        result += f'- {item_name}: file_size={file_size} bytes, is_dir={is_dir}\n'
         
    return result
   
        