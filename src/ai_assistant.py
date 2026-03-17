def respond(user_input: str, memory: list[tuple[str, str]]) -> str:
    text = user_input.strip().lower()

    if not text:
        return "Please type something."

    greetings = ["hello", "hi", "hey", "salam"]
    if any(word in text for word in greetings):
        return "Hello Sag. I remember this conversation while we chat."

    if "your name" in text:
        return "I am your first AI assistant script."

    if "how are you" in text:
        return "I am functioning well and ready to help."

    if "help" in text:
        return "You can greet me, ask my name, ask what I remember, or ask for the last thing you said."

    if "what do you remember" in text:
        if not memory:
            return "I do not remember anything yet."
        return f"I remember {len(memory)} messages in this session."

    if "last thing i said" in text:
        user_messages = [msg for speaker, msg in memory if speaker == "user"]
        if not user_messages:
            return "You have not said anything yet."
        return f'The last thing you said was: "{user_messages[-1]}"'

    if "think" in text or "idea" in text:
        return "My next step is to grow from memory into a smarter assistant with files, tools, and models."

    if "exit" in text or "quit" in text:
        return "Goodbye."

    return f"You said: {user_input}"


def main() -> None:
    memory: list[tuple[str, str]] = []

    print("AI Assistant started. Type 'exit' to stop.")

    while True:
        user_input = input("You: ")
        memory.append(("user", user_input))

        reply = respond(user_input, memory[:-1])
        print(f"AI: {reply}")
        memory.append(("assistant", reply))

        if user_input.strip().lower() in {"exit", "quit"}:
            break


if __name__ == "__main__":
    main()
