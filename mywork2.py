import tkinter as tk
import random

with open(r"C:\Users\jorel_\Downloads\randomJokes.txt", "r") as file:
    jokes = file.readlines()

current_punchline = ""

def tell_joke():
    global current_punchline
    setup, current_punchline = random.choice(jokes).strip().split("?", 1)
    joke_label.config(text=setup + "?")
    punchline_label.config(text="")

def show_punchline():
    punchline_label.config(text=current_punchline)

def clear_widget():
    joke_label.config(text="click it again")
    punchline_label.config(text="")


#labels
root = tk.Tk()
root.title("Joke Teller")
root.geometry("400x400")
root.resizable(False, False)

title_label = tk.Label(root, text="Alexa's joke", font=("Arial", 16, "bold"))
title_label.pack(pady=10)
joke_label = tk.Label(root, text="click the button to hear a joke", wraplength=350, font=("Arial", 12))
joke_label.pack(pady=10)

punchline_label = tk.Label(root, text="", wraplength=350, font=("Arial", 12))
punchline_label.pack(pady=20)

button1 = tk.Button(root, text="tell me a joke", command=tell_joke)
button1.pack(pady=10)
button2 = tk.Button(root, text="why", command=show_punchline)
button2.pack(pady=10)
button3 = tk.Button(root, text="Destroy", command=clear_widget)
button3.pack(pady=10)

root.mainloop()
