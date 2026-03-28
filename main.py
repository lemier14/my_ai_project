import os

import argparse

from dotenv import load_dotenv

from prompt import *

from functions.call_function import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

from google.genai import types

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


def call_model(messages):
    return client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        ),
    )



def main():
    print("Hello from my-ai-project!")

    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY")

    if args.verbose == True:
        print(f"User_prompt: {args.user_prompt}")
        print("Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print("Response tokens: {response.usage_metadata.candidates_token_count}")

    for _ in range(20):
        response = call_model(messages)


        if response.usage_metadata == None:
            raise RuntimeError("No usage metadata")


         # ✅ Add model responses to history FIRST
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)


        function_calls =  response.function_calls
        function_responses = []


        if function_calls:
            for function_call in function_calls:
        # Call the function
                function_call_result = call_function(function_call)

        # Validate parts
                if not function_call_result.parts:
                    raise RuntimeError("Function result has no parts")

                part = function_call_result.parts[0]

        # Validate function_response
                if not part.function_response:
                    raise RuntimeError("Missing function_response")

        # Validate actual response
                if part.function_response.response is None:
                    raise RuntimeError("Function response is None")

        # Store result
                function_responses.append(part)

        # Verbose output
                if args.verbose:
                    print(f"-> {part.function_response.response}")

             # ✅ Feed function results back into conversation
            messages.append(
                types.Content(role="user", parts=function_responses)
            )

        else:
            print("Final response:")
            print(response.text)
            return


# ❌ If loop finishes without resolution
    print("Error: Reached maximum iterations without final response.")
    exit(1)


if __name__ == "__main__":
    main()
