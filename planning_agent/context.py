import tiktoken

from planning_agent.config import MODEL_NAME
from planning_agent.prompts import compression_prompt


# function to count tokens using tiktoken and return the count
def count_tokens(messages: list) -> int:
    encoding = tiktoken.get_encoding("cl100k_base")
    total_token = 0
    for message in messages:
        if message.get("content") is None:
            continue
        total_token += len(encoding.encode(message["content"]))
    
    return total_token

# function to check if threshold reached
def threshold_check(messages: list) -> bool:
    return count_tokens(messages) > 6000


#function used to compress the old messages and keep only last user message and all assistant and tools calls after that
def compression_triggered(messages, llm):

    #spliting old messages for summarizing and keep last user message preserved
    split_index = 0
    for i in range(len(messages)-1, 0, -1):
        if messages[i]["role"] == "user":
            split_index = i
            break

    preserved_messages = messages[split_index:]
    old_messages = messages[1:split_index]

    old_messages_txt = ""
    for message in old_messages:
        if message.get("content") is None:
            continue
        old_messages_txt += message["role"] + ": " + message["content"] + "\n"


    summary_messages = [{"role": "system", "content" : compression_prompt}, {"role": "user", "content" : old_messages_txt}]
    response = llm.chat.completions.create(
        model = MODEL_NAME,
        messages = summary_messages,
    )
    summary = response.choices[0].message.content

    message_rebuilt = [messages[0], {"role":"system", "content":summary}, *preserved_messages]

    return message_rebuilt
