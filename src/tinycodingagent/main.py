from tinycodingagent.llm import chat
from tinycodingagent.tools import run_tool,TOOLS


def main():
    # The conversation history. It starts with one system message.
    messages = [
        {"role": "system", "content": "You are a helpful coding assistant."}
    ]

    print("Chat started. Type 'exit' to quit.")

    while True:
        
           

        
        try:
            user_text = input("Give input to chatting:") 
        except (KeyboardInterrupt,EOFError) as k:
            print("\nSagol!")
            break
        
        if (user_text).lower().strip() == "exit":
          print("Bye!")
          break



        
        #   hint: messages.append({"role": ..., "content": ...})
        messages.append({"role": "user", "content": user_text})
        while True:
            reply = chat(messages,TOOLS)
            messages.append(reply)
            if "tool_calls" in reply:
                for tool in reply["tool_calls"]:
                    print(f"Tool name:{tool["function"]["name"]}")
                    tool_name=tool["function"]["name"]
                    tool_arguments=tool["function"]["arguments"]
                    answer=run_tool(tool_name,tool_arguments)
                    print(answer)
                    messages.append({"role": "tool", "content": answer})
            else:
                 print(reply["content"])
                 break
        
       
        
       
       



        
        
       
