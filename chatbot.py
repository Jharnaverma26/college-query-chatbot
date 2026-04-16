import json
import random
import nltk
from nltk.tokenize import word_tokenize

# Download once
nltk.download('punkt_tab')

# Load data
with open('intents.json') as file:
    data = json.load(file)

print("🎓 Bot: Welcome to College Chatbot!")
print("Ask me about courses, fees, admission, hostel etc.")
print("Type 'bye' to exit\n")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("🎓 Bot: Goodbye! Best of luck 😊")
        break

    words = word_tokenize(user)
    found = False

    # Save chat log
    with open("chat_log.txt", "a") as f:
        f.write("You: " + user + "\n")

    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = pattern.lower().split()

            if any(word in words for word in pattern_words):
                response = random.choice(intent['responses'])
                print("🎓 Bot:", response)

                with open("chat_log.txt", "a") as f:
                    f.write("Bot: " + response + "\n\n")

                found = True
                break
        if found:
            break

    if not found:
        print("🎓 Bot: Sorry, I didn't understand. Try asking about courses, fees, admission etc.")