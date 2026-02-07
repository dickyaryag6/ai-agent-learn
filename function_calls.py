from google.genai import types
from functions import get_file_content, write_file, get_files_info, run_python_file

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["directory"],
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Display content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file location relative to the working directory"
            )
        }
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write new file or overwrite existing file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file location relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="the content of the file"
            ),
        }
    )
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="to execute python file with python3 intepreter, accept additional args as an array",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file location relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="arguments needed to run the file properly",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="the value inside of the array"
                )
            ),
        }
    )
)

function_map = {
    "get_file_content": get_file_content.get_file_content,
    "run_python_file": run_python_file.run_python_file,
    "write_file": write_file.write_file,
    "get_files_info": get_files_info.get_files_info,
}

def call_function(function_call, verbose=False):
    function_name = function_call.name or ""
    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")
        
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
    )
        
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"
    
    print(function_name)
    
    print(function_map[function_name])
    
    result = function_map[function_name](**args)
    
    print("result : ",result)
        
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )   

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info, 
        schema_write_file, 
        schema_get_file_content, 
        schema_run_python_file
    ],
)
