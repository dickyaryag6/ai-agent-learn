import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
        
    _, ext = os.path.splitext(file_path)
    if ext != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(path, file_path))
    
    if os.path.commonpath([target_file, path]) != path:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    try:
        
        command = ["python3", target_file]
        if args is not None:
            if isinstance(args, str):
                command.append(args)
            elif isinstance(args, list):
                command.extend(args)
            else:
                return "args are not valid"

        output = subprocess.run(
            args=command,
            cwd=path, 
            capture_output=True, 
            timeout=30, 
            text=True, 
            )
        
        if output.returncode != 0:
            return f'Process exited with code {output.returncode}'
        
        output_string = f'''
        STDOUT: {output.stdout}
        STDERR: {output.stderr}
        '''
        
        if output.stdout == "" and output.stderr == "":
            return "No output produced"
        else:
            return output_string
        
    except Exception as e:
        return f"Error: executing Python file: {e}"