import tkinter as tk
from tkinter import scrolledtext

from bot2 import RestaurantChatBot


class ChatbotGUI:
    def __init__(self, root):
        self.bot = RestaurantChatBot()

        self.root = root
        self.root.title("Restaurant Chatbot")

        self.chat_history = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, width=50, height=20, state='disabled')
        self.chat_history.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.user_input = tk.Entry(self.root, width=40)
        self.user_input.grid(row=1, column=0, padx=10, pady=5)

        self.user_input.bind("<Return>", self.send_message)

        self.send_button = tk.Button(
            self.root, text="Send", command=self.send_message)
        self.send_button.grid(row=1, column=1, padx=10, pady=5)

        self.display_message(
            "Bot", "Welcome to our restaurant! How can I assist you today?")

    def display_message(self, sender, message):

        self.chat_history.config(state='normal')
        self.chat_history.insert(tk.END, f"{sender}: {message}\n")
        self.chat_history.yview(tk.END)
        self.chat_history.config(state='disabled')

    def send_message(self, event=None):

        user_message = self.user_input.get().strip()
        if user_message:
            self.display_message("You", user_message)
            self.user_input.delete(0, tk.END)

            bot_response = self.bot.get_response(user_message)
            self.display_message("Bot", bot_response)


if __name__ == "__main__":
    root = tk.Tk()
    gui = ChatbotGUI(root)
    root.mainloop()
