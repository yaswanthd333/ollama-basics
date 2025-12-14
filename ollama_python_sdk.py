import ollama

def run_chat():
    print("--- Chat with Tarry ---")

    conversation_history = []

    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() in ['quit']:
            print("Goodbye! See you again")
            break
        conversation_history.append({'role': 'user', 'content': user_input})

        try:
            print("\nOllama: ", end="", flush=True)
            stream = ollama.chat(
                model='mistral:7b-instruct-v0.2-q4_K_M',
                messages=conversation_history,
                stream=True
            )

            full_response = ""
            for chunk in stream:
                part = chunk['message']['content']
                print(part, end="", flush=True)
                full_response += part
            conversation_history.append({'role': 'assistant', 'content': full_response})
            print()

        except Exception as e:
            print(f"\nError occurred: {e}")

if __name__ == "__main__":
    run_chat()