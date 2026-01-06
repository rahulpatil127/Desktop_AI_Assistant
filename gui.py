import tkinter as tk

app = tk.Tk()
app.title("Castrix – AI Assistant")
app.geometry("400x600")

# Title
title = tk.Label(app, text="Castrix – AI Assistant", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Conversation box
chat_box = tk.Text(app, font=("Arial", 12), state="disabled", wrap="word")
chat_box.pack(padx=10, pady=10, fill="both", expand=True)

def add_message(sender, message):
    chat_box.config(state="normal")
    chat_box.insert("end", f"{sender}: {message}\n\n")
    chat_box.config(state="disabled")
    chat_box.see("end")

# Example test
add_message("You","rahul called ")
add_message("Castrix", "Hello Manisha, how can I help you?")

app.mainloop()

