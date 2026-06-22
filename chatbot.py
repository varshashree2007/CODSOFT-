# CodSoft AI Internship
# Task 1 - Rule-Based Chatbot
# Created by Varsha Shree

print("🤖 Welcome to Varsha's Smart ChatBot!")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi":
        print("Bot: Hello! Nice to meet you.")

    elif user_input == "hello":
        print("Bot: Hi there! How can I help you today?")

    elif user_input == "how are you":
        print("Bot: I am doing well. Thank you for asking!")

    elif user_input == "what is your name":
        print("Bot: My name is Varsha's Smart ChatBot.")

    elif user_input == "who created you":
        print("Bot: I was created by Varsha as part of an AI internship project.")

    elif user_input == "good morning":
        print("Bot: Good morning! Have a wonderful day.")

    elif user_input == "good afternoon":
        print("Bot: Good afternoon! Hope you're having a great day.")

    elif user_input == "good evening":
        print("Bot: Good evening! How was your day?")

    elif user_input == "favorite color":
        print("Bot: I like all colors, but blue is one of my favorites!")

    elif user_input == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user_input == "thank you":
        print("Bot: You're welcome! Happy to help.")

    elif user_input == "help":
        print("Bot: You can greet me, ask my name, ask how I am, ask who created me, ask my favorite color, ask for a joke, or type 'bye' to exit.")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")