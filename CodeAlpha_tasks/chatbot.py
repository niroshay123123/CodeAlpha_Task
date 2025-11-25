import tkinter as tk
from tkinter import scrolledtext

# ------------------ BOT LOGIC ------------------
def get_bot_response(msg):
    msg = msg.lower()

    if msg in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"
    elif "how are you" in msg:
        return "I'm doing great! Thanks for asking."
    elif "name" in msg:
        return "I'm your simple GUI chatbot."
    elif "bye" in msg:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand that."


# ------------------ SEND MESSAGE ------------------
def send_message():
    user_msg = entry_box.get().strip()
    if user_msg == "":
        return

    # Show user message
    chat_area.insert(tk.END, "You: " + user_msg + "\n")

    # Bot response
    bot_reply = get_bot_response(user_msg)
    chat_area.insert(tk.END, "Bot: " + bot_reply + "\n\n")

    entry_box.delete(0, tk.END)
    chat_area.see(tk.END)


# ------------------ GUI ------------------
root = tk.Tk()
root.title("Chatbot GUI")
root.geometry("500x600")

# Chat display area
chat_area = scrolledtext.ScrolledText(root, font=("Arial", 12))
chat_area.pack(expand=True, fill="both")
chat_area.config(state="normal")

# Entry area
entry_box = tk.Entry(root, font=("Arial", 14))
entry_box.pack(fill="x", padx=10, pady=10)

# Send button
send_button = tk.Button(root, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(pady=5)

# Enter key triggers send
root.bind("<Return>", lambda event: send_message())

root.mainloop()
