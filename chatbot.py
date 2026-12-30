
print("================================")
print("       WELCOME TO CHATBOT")
print("================================")

print("Chatbot: Hello! I am your Python chatbot.")
print("Chatbot: Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Chatbot: Hello! How are you?")

    elif user == "how are you":
        print("Chatbot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Chatbot: My name is Python Bot.")

    elif user == "who created you":
        print("Chatbot: I was created using Python.")

    elif user == "what can you do":
        print("Chatbot: I can chat with you!")

    elif user == "thank you":
        print("Chatbot: You are welcome!")

    elif user == "who are you":
        print("Chatbot: I am your Python chatbot.")

    elif user == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    else:
        print("Chatbot: Sorry, I don't understand.")
