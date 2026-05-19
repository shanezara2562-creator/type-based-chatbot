print("Welcome to rulebased AI chatbot")
print("Type'bye'to exit.\n")

while True:
    user=input("YOU:").lower()
    if user=="hi"or user=="hello":
        print("Bot:Hello!How can i help you?")
    elif user=="how are you?":
        print("Bot:I am fine and ready to help!")
    elif user=="what is your name":
        print("Bot:I am a rule-based chatbot")
    elif user=="time":
        print("Bot:Sorry,I cannot tell time yet")
    elif user=="bye":
        print("Bot:GoodBye!")
        break
    else:
    
        print("Bot:Sorry,I don't understand that")
