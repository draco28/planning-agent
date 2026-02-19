from openai import OpenAI

from planning_agent.config import MODEL_NAME
from planning_agent.tools import tools, execute_tool
from planning_agent.prompts import system_prompt

import json

def agent_loop():

    messages = [{"role": "system", "content": system_prompt}]

    llm = OpenAI()
    
    # Outer loop: handles user input and exits
    while True:

        user_input = input("Enter your request: ")

        if user_input.lower() == "exit":
            break
    
        messages.append({"role": "user", "content": user_input})
    
        # Inner loop: handles tool calls and LLM responses
        while True:
        
            response = llm.chat.completions.create(
                model = MODEL_NAME,
                messages = messages,
                tools = tools
            )
        
            message = response.choices[0].message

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



