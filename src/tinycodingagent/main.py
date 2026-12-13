from tinycodingagent.llm import chat



def main():
    # The conversation history. It starts with one system message.
    messages = [
        {"role": "system", "content": "You are a helpful coding assistant."}
    ]

    print("Chat started. Type 'exit' to quit.")

    while True:
        # TODO 1: read what the user types, using input("> ")
        user_text = input("Give input to chatting:")

        # TODO 2: if user_text is "exit", stop the loop (use: break)
        if user_text=="exit":
            break



        # TODO 3: add the user's message to messages
        #   hint: messages.append({"role": ..., "content": ...})
        messages.append({"role": "user", "content": user_text})

        # TODO 4: call chat() with messages and save the result in `reply`
        reply = chat(messages)

        # TODO 5: print the text of the reply
        #   hint: the text is in reply["content"]
        
        print(reply["content"],sep="/n")
        



        # TODO 6: add the reply to messages so the model remembers it
        #   (why? see your note "LLM Has No Memory")
        messages.append(reply)
