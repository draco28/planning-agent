from openai import OpenAI

from planning_agent.config import MODEL_NAME, API_KEY, BASE_URL
from planning_agent.tools import tools, execute_tool
from planning_agent.prompts import system_prompt
from planning_agent.context import threshold_check, compression_triggered, count_tokens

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

            #Threshold check on each iteration
            print(f"current token consumed : {count_tokens(messages)}")
            if threshold_check(messages):
                previous_tokens = count_tokens(messages)
                messages = compression_triggered(messages, llm)
                compressed_tokens = count_tokens(messages)
                print(f"Context compressed : {previous_tokens} to {compressed_tokens}")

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
                messages.append(message.model_dump())
                for tool_call in message.tool_calls:
                    arguments = json.loads(tool_call.function.arguments)
                    result = execute_tool(tool_call.function.name, arguments, messages=messages, llm=llm)
                    messages.append({"role": "tool","tool_call_id": tool_call.id, "content": result})
                
            else:
                # Return final response
                messages.append({"role": "assistant", "content": message.content})
                print(message.content)
                break




