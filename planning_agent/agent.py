from openai import OpenAI

from planning_agent.config import MODEL_NAME, API_KEY, BASE_URL
from planning_agent.tools import tools, execute_tool
from planning_agent.prompts import system_prompt

import json

def agent_loop():

    messages = [{"role": "system", "content": system_prompt}]

    llm = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    
    # Outer loop: handles user input and exits
    while True:

        user_input = input("Enter your request: ")

        if user_input.lower() == "exit":
            break
    
        messages.append({"role": "user", "content": user_input})
    
        # Inner loop: handles tool calls and LLM responses
        max_iterations = 10
        iteration = 0
        while True:

            # Graceful exit if max iterations reached
            if iteration >= max_iterations:
                graceful_exit = llm.chat.completions.create(
                    model = MODEL_NAME,
                    messages = messages,
                )
                messages.append({"role": "assistant", "content": graceful_exit.choices[0].message.content})
                print(graceful_exit.choices[0].message.content)
                break
            
            iteration += 1
        
            response = llm.chat.completions.create(
                model = MODEL_NAME,
                messages = messages,
                tools = tools,
                tool_choice = "auto"
            )
        
            message = response.choices[0].message
            #print(f"DEBUG: tool_calls = {message.tool_calls}, content = {message.content[:50] if message.content else 'None'}")

            if message.tool_calls:
                # Execute tool calls
                messages.append(message)
                for tool_call in message.tool_calls:
                    arguments = json.loads(tool_call.function.arguments)
                    result = execute_tool(tool_call.function.name, arguments)
                    messages.append({"role": "tool","tool_call_id": tool_call.id, "content": result})
                
            else:
                # Return final response
                messages.append({"role": "assistant", "content": message.content})
                print(message.content)
                break



