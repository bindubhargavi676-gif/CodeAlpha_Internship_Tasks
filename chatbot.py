print("Welcome to My Chatbot!")

name = input("Enter your name: ")

print("Hello", name)

while True:
    message = input("You: ").lower()

    if message == "hello":
        print("Bot: Hi!")

    elif message == "how are you":
        print("Bot: I am fine!")

    elif message == "what is your name":
        print("Bot: I am Python Chatbot.")

    elif message == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")