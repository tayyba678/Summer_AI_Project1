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

    print("Bot: I heard you say:", user)