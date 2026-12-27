import ollama 
import json
import Tools as tools

function_map ={
    "create_file":tools.create_file,
    "list_files":tools.list_files
}

tools_list = list(function_map.values())

messages = [{
    "role":"system",
    "content":"You are a simple AI assistant. Answer the user queries in just one or two lines."
}]

while True:
    user_in = input("User: ")
    if user_in.lower() == "/exit":
        break
    messages.append({
        "role":"user",
        "content":user_in
    })
    
    while True:
        response = ollama.chat(model="qwen3.5:4b", messages=messages, tools=tools_list)
        message = response.message
        messages.append(message)
        
        if not message.tool_calls :
            print("AI: ", message.content)
            break
        
        for call in message.tool_calls :
            name = call.function.name
            args = call.function.arguments
            print(f"[Tool] {name}({args})")

            fn = function_map.get(name)
            
            if fn is None:
                result = f"Tool not found {name}"
            else:
                try:
                    result = fn(**args)
                except Exception as exe:
                    result = f"Error: {exe}"
            messages.append({
                "role":"tool",
                "tool_name":name,
                "content":str(result)
            })