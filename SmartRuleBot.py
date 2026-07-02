print("#############################################")
print("########  Welcome to SmartRuleBot  ##########")
print("#############################################")
print("Type 'bye', 'exit', or 'quit' to leave.\n")

while True:

    user = input("You: ")

    user = user.lower()

    if user == "bye" or user == "exit" or user == "quit":
        print("Bot: Goodbye! Have a nice day.")
        break
    elif user == "hi" or user == "hello" or user == "hey":
        print("Bot: Hello! How can I help you today?")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is SmartBot.")

    else:
        print("Bot: Sorry, I don't understand thhiat.")
