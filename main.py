import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from function_calls import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

def main():
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="chat")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    if len(args.user_prompt) == 0:
        print("need some prompt")
        sys.exit(1)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    try:
        for i in range(20):
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                ),
            )
            
            # print("full response :", response)
            
            if response is None or response.usage_metadata is None:
                print("response is invalid")
                
            if args.verbose:
                print(f"user prompt : {args.user_prompt}")
                print(f"prompt tokens : {response.usage_metadata.prompt_token_count}")
                print(f"response tokens : {response.usage_metadata.candidates_token_count}")
                
            # function_result = []
            
            if response.candidates:
                for candidate in response.candidates:
                    if candidate is None or candidate.content is None:
                        continue
                    messages.append(candidate.content)
                    # print("candidate : ", candidate.content)
                    

            if response.function_calls:
                for fn in response.function_calls:
                    call_function_result = call_function(fn, args.verbose)
                    messages.append(call_function_result)
                    
                    # print("call_function_result : ",call_function_result)
                    # print(f"Calling functi on: {fn.name}({fn.args})") 
                    
                    # print("sebelum parts")
                    
                    # if call_function_result.parts is None:
                    #     raise Exception("Condition not met")
                    # if call_function.parts[0].function_response is None:
                    #     raise Exception("Condition not met")
                    # if call_function.parts[0].function_response.response is None:
                    #     raise Exception("Condition not met")
                    
                    # messages.append(types.Content(role="user", parts=call_function_result))
                    
                    # function_result.append(call_function_result.parts[0])
                    
                    # if args.verbose:
                    #     print(f"-> {call_function_result.parts[0].function_response.response}")
                        
            else:
                print("Final response : \n",response.text)
                return
            
            # print("current response : \n", response.text)

                
        print("reached maximum number of calls of 5")        
        sys.exit(1)
                
    except Exception as e:
        print(f"Error : {e}")


if __name__ == "__main__":
    main()
