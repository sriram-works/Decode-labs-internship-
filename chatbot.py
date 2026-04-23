from datetime import datetime
import pytz

print("🤖 DecodeBot: Hello! I am your smart assistant 🚀")
print("Ask me anything (type 'bye' to exit)\n")

# Indian Timezone
india = pytz.timezone("Asia/Kolkata")

while True:
    user = input("You: ").lower().strip()

    # Exit
    if "bye" in user or "exit" in user or "quit" in user:
        print("🤖 DecodeBot: Goodbye! Have a great day 🚀")
        break

    # Greetings
    elif any(word in user for word in ["hi", "hello", "hey"]):
        print("🤖 DecodeBot: Hello! How can I help you?")

    # Name
    elif "name" in user:
        print("🤖 DecodeBot: I am DecodeBot, your assistant.")

    # Creator
    elif "who created" in user or "creator" in user:
        print("🤖 DecodeBot: I was created as part of an AI internship project!")

    # How are you
    elif "how are you" in user:
        print("🤖 DecodeBot: I'm doing great! 😄")

    # Time (Real IST)
    elif "time" in user:
        now = datetime.now(india)
        print("🤖 DecodeBot: Current Indian time is", now.strftime("%I:%M:%S %p"))

    # Date
    elif "date" in user or "day" in user:
        now = datetime.now(india)
        print("🤖 DecodeBot: Today's date is", now.strftime("%d-%m-%Y"))

    # Help / Purpose
    elif any(word in user for word in ["help", "purpose", "what can you do"]):
        print("🤖 DecodeBot: I can chat, tell time/date, and do simple calculations!")

    # Joke
    elif "joke" in user:
        print("🤖 DecodeBot: Why do programmers hate bugs? Because they can't debug life 😂")

    # Fact
    elif "fact" in user:
        print("🤖 DecodeBot: Python is one of the most popular programming languages!")

    # Thanks
    elif "thank" in user:
        print("🤖 DecodeBot: You're welcome! 😊")

    # Sorry
    elif "sorry" in user:
        print("🤖 DecodeBot: No problem at all 😄")

    # Simple Math (Addition & Subtraction)
    elif "+" in user or "-" in user:
        try:
            expression = user.replace(" ", "")

            if "+" in expression:
                a, b = expression.split("+")
                result = float(a) + float(b)
                print(f"🤖 DecodeBot: The answer is {result}")

            elif "-" in expression:
                a, b = expression.split("-")
                result = float(a) - float(b)
                print(f"🤖 DecodeBot: The answer is {result}")

        except:
            print("🤖 DecodeBot: Please enter a valid calculation like 2+3")

    # Default
    else:
        print("🤖 DecodeBot: I'm not sure I understand. Can you rephrase that?")