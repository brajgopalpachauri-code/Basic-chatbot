while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: I am a Python Chatbot.")

    elif user == "help":
        print("Bot: You can ask:")
        print("- hello")
        print("- how are you")
        print("- what is your name")
        print("- bye")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")