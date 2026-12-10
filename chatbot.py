"""CodeAlpha Task 4: Basic Rule-Based Chatbot."""


def get_response(message):
    """Return a predefined reply based on the user's message."""
    text = message.lower().strip()

    if text in ("hello", "hi", "hey"):
        return "Hi!"
    elif text == "how are you":
        return "I'm fine, thanks!"
    elif text in ("what is your name", "your name", "who are you"):
        return "I'm a simple rule-based chatbot."
    elif text in ("help", "what can you do"):
        return "Try saying: hello, how are you, what is your name, or bye."
    elif text in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' for ideas."


def main():
    print("Chatbot: Hello! Type something (say 'bye' to exit).")
    while True:
        user = input("You: ")
        reply = get_response(user)
        print("Chatbot:", reply)
        if user.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
