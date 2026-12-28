import random
import datetime
print("Hello! i'm your chatbot. Type 'bye' to exit.")
tasks = []
while True:
    user = input("You: ").lower().strip()
    if "hello" in user or "hi" in user:
        print("Bot:Hi there!How can i help you?")
    elif "how are you" in user:
        print("Bot:i'm fine Thank you,how are you?")
    elif "name" in user:
        print("Bot:My name is chatbot!")
    elif "time" in user:
        now = datetime.datetime.now()
        print("Bot:Current time is",now.strftime("%H:%M"))
    elif "date" in user:
        now = datetime.datetime.now()
        print("Bot: Today's date is", now.strftime("%d-%m-%Y"))
    elif "year" in user:
        now = datetime.datetime.now()
        print("Bot: Current year is", now.year())
    elif "joke" in user:
        jokes = ["Why do programming hate nature? Too many bugs!",
            "why did the developer go broke?He used up all his cache!",
            "what do you call a fish without eyes?A fsh!"]
        print("Bot:",random.choice(jokes))
    elif "help" in user:
        print("Bot: i can do - hello,how are you,python,time,joke,bye")
    elif "bye" in user:
        print("Bot:bye! Have a great day!")
        break
    elif "python" in user:
        print("Bot:python is a programming language.")
    elif "calc" in user:
        num1 = float(input("Bot:Enter first number: "))
        op = input("Bot:Enter + - */ :")
        num2 = float(input("Bot:Enter second number: "))
        if op == "+":
            print("Bot:Answer is",num1 + num2)
        elif op == "-":
            print("Bot:Answer is",num1 - num2)
        elif op == "*":
            print("Bot:Answer is",num1 * num2)
        elif op == "/":
            print("Bot:Answer is",num1 / num2)
    elif "todo" in user:
        print("Bot: To Do List")
        print("1.Add Task")
        print("2.View Tasks")
        print("3.Exit")
        choice = input("Enter your task: ")
        if choice == "1":
           task = input("Enter your task: ")
           tasks.append(task)
           print("Bot: Task added successfully!")
        elif choice == "2":
            print("Bot: Your Tasks")
            for task in tasks:
                print(task)
        elif choice == "3":
            print("Bot: Exiting To-Do List!")
    else:
        print("Bot:Sorry,i don't understand.Type help")
