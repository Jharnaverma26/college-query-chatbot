import tkinter as tk
from tkinter import scrolledtext
import json
import random
from datetime import datetime

# Load intents
with open('intents.json', 'r') as file:
    data = json.load(file)

# Bot response
def get_response(user_input):
    user_input = user_input.lower()

    for intent in data['intents']:
        for pattern in intent['patterns']:
            if pattern.lower() in user_input:
                return random.choice(intent['responses'])

    return "Sorry, I didn't understand. Please ask about courses, fees, hostel, or admission."

# Send message
def send_message(event=None):
    user_input = entry.get()

    if user_input.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_input + "\n", "user")

    response = get_response(user_input)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    entry.delete(0, tk.END)

# Clear chat
def clear_chat():
    chat_area.delete('1.0', tk.END)
    show_welcome_message()

# Welcome message
def show_welcome_message():
    time_now = datetime.now().strftime("%d-%m-%Y %H:%M")
    welcome_text = (
        f"Bot: Welcome to Amity University Raipur Admission Assistant! [{time_now}]\n"
        "You can ask about:\n"
        "1. Courses\n"
        "2. Fees\n"
        "3. Hostel\n"
        "4. Admission\n\n"
    )
    chat_area.insert(tk.END, welcome_text, "bot")

# Main window
root = tk.Tk()
root.title("🎓 Amity University Raipur Chatbot")
root.geometry("700x600")
root.config(bg="#dbeafe")

# Logo / Header
header = tk.Label(
    root,
    text="🎓 Amity University Raipur\nCollege Admission Assistant",
    font=("Arial", 18, "bold"),
    bg="#1e3a8a",
    fg="white",
    pady=15
)
header.pack(fill="x")

# Chat area
chat_area = scrolledtext.ScrolledText(
    root,
    width=75,
    height=22,
    font=("Arial", 11),
    bg="white"
)
chat_area.pack(pady=15)

chat_area.tag_config("user", foreground="blue")
chat_area.tag_config("bot", foreground="green")

# Input frame
input_frame = tk.Frame(root, bg="#dbeafe")
input_frame.pack(pady=10)

# Entry field
entry = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 12),
    bd=3
)
entry.grid(row=0, column=0, padx=5)

# Enter key support
entry.bind("<Return>", send_message)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    padx=12,
    command=send_message
)
send_button.grid(row=0, column=1, padx=5)

# Clear button
clear_button = tk.Button(
    input_frame,
    text="Clear Chat",
    font=("Arial", 11, "bold"),
    bg="#dc2626",
    fg="white",
    padx=12,
    command=clear_chat
)
clear_button.grid(row=0, column=2, padx=5)

# Initial welcome
show_welcome_message()

# Run
root.mainloop()