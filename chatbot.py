"""CodeAlpha Task 4 - Basic Rule-Based Chatbot."""
from datetime import datetime


def get_response(message):
    """Return the bot's reply for a user message (rule-based)."""
    msg = message.lower().strip()

    if msg in ("hello", "hi", "hey"):
        return "Hi!"
    elif "how are you" in msg:
        return "I'm fine, thanks!"
    elif "your name" in msg:
        return "I'm CodeBot, a simple Python chatbot."
    elif "time" in msg:
        return "The time is " + datetime.now().strftime("%H:%M:%S")
    elif "help" in msg:
        return "Try: hello, how are you, your name, time, or bye."
    elif msg in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I know."


def main():
    print("CodeBot: Hello! Type 'bye' to exit.")
    while True:
        user = input("You: ")
        reply = get_response(user)
        print("CodeBot:", reply)
        if user.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
