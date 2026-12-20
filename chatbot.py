
# CodeAlpha Task 3: Basic Chatbot

# Function to start chatbot
def chatbot():

    print("==============================")
    print("     WELCOME TO CHATBOT")
    print("==============================")

    print("\nChatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: You can type 'bye' to exit.")

    # Chat loop
    while True:

        user_input = input("\nYou: ").lower()

        # Check user input and give response
        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Chatbot: I am CodeAlpha Bot.")

        elif user_input == "what can you do":
            print("Chatbot: I can answer simple questions.")

        elif user_input == "thank you":
            print("Chatbot: You're welcome!")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Call the chatbot function
chatbot()
