print("#############################################")
print("########  Welcome to SmartRuleBot  ##########")
print("#############################################")
print("Type 'bye', 'exit', or 'quit' to leave.\n")


jokes = [
    "Why did the computer get cold?\nBecause it forgot to close its Windows.",

    "Why was the computer late?\nBecause it had a hard drive.",

    "Why did the programmer quit his job?\nBecause he didn't get arrays.",

    "Why was the keyboard always tired?\nBecause it had too many shifts.",

    "Why did the laptop visit the doctor?\nIt had a virus.",

    "Why did the programmer stay calm?\nBecause they knew how to handle exceptions.",

    "Why don't robots ever get scared?\nBecause they always keep their nerves under control.",

    "Why was the Wi-Fi feeling down?\nBecause everyone kept disconnecting from it.",

    "Why did the smartphone need glasses?\nBecause it lost all its contacts.",

    "Why was the computer so smart?\nBecause it had a lot of memory."
]

joke_index = 0

while True:

    user = input("You: ")

    user = user.lower()

    if user == "bye" or user == "exit" or user == "quit" or user == "by":
        print("Bot: Goodbye! Have a nice day.")
        break
    elif user == "hi" or user == "hello" or user == "hey" or user == "hy":
        print("Bot: Hello! How can I help you today?")


    elif user == "what is your name" or user == "what's your name" or user == "your name" or user == "name":
        print("Bot: My name is SmartBot.")
    elif user in ["thank you", "thanks", "thx"]:
        print("Bot: You're welcome!")

    elif user == "who created you":
        print("Bot: I was created by Tayyba.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking. What about you?")
    elif user == "i am good":
        print("Bot: That's great to hear!")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions. That was defined by my creator.")

    elif user == "help":
        print("Bot: You can ask me:")
        print("- Hello")
        print("- How are you")
        print("- What is your name")
        print("- Who created you")
        print("- What is Python")
        print("- What is AI")
        print("- Tell me a joke")
        print("- Thank you")
        print("- Bye")

    elif user == "what is your purpose":
        print("Bot: My purpose is to assist users with predefined questions and provide information.")
    elif user == "The joke was funny" or user == "funny":
        print("Bot: I knew it! I have a great sense of humor.")
    elif user == "what is python" or user == "python":
        print("Bot: Python is a popular programming language.")

    elif user == "what is ai"  or user == "ai":
        print("Bot: AI stands for Artificial Intelligence.")


    elif user == "tell me a joke" or user == "joke" or user == "make me laugh":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")
    elif user == "tell me a joke":
        joke_index = 0
        print("Bot:", jokes[joke_index])

    elif user == "tell me more" or user == "another joke" or user == "more jokes":
        joke_index = joke_index + 1

        if joke_index < len(jokes):
            print("Bot:", jokes[joke_index])
        else:
            print("Bot: Sorry! I don't have any more jokes.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "good morning":
        print("Bot: Good morning! Have a wonderful day.")

    elif user == "good night":
        print("Bot: Good night! Sweet dreams.")


    else:
        print("Bot: Sorry, I don't understand that.")
