import tkinter as tk
import random
from PIL import Image, ImageTk
import ctypes

sound_dir = r"C:\Users\Jorell\Downloads\Codelab Assessment True\sounds3"

sounds = [
    sound_dir + r"\Male Cough - Sound Effect for editing.mp3",
    sound_dir + r"\Sitcom Laugh Track.mp3",
    sound_dir + r"\Crickets (Awkward Silence) - Sound Effect (HD).mp3"
]

def play_sound(path, alias):
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f"close {alias}", None, 0, None)
    winmm.mciSendStringW(f'open "{path}" alias {alias}', None, 0, None)
    winmm.mciSendStringW(f"play {alias}", None, 0, None)

with open(r"C:\Users\Jorell\Downloads\Codelab Assessment True\randomJokes.txt", "r") as file:
    jokes = file.readlines()

current_punchline = ""

def tell_joke():
    global current_punchline
    setup, current_punchline = random.choice(jokes).strip().split("?", 1)
    joke_label.config(text=setup + "?")
    punchline_label.config(text="")

def show_punchline():
    punchline_label.config(text=current_punchline)
    play_sound(random.choice(sounds), "fx")

def clear_widget():
    joke_label.config(text="click it again")
    punchline_label.config(text="")

PAD = 10                      # red border thickness
W, H = 530, 520               # window size
STAGE_W, STAGE_H = W - 2 * PAD, 340

root = tk.Tk()
root.title("Joke Teller")
root.geometry(f"{W}x{H}")
root.resizable(False, False)
root.configure(bg="red")      # the red border

# white area inside the red border
inner = tk.Frame(root, bg="white")
inner.pack(fill="both", expand=True, padx=PAD, pady=PAD)

# stage image fills the top
img = ImageTk.PhotoImage(
    Image.open(r"C:\Users\Jorell\Downloads\Codelab Assessment True\Spotlight Singer on Stage.png")
    .convert("RGBA")
    .resize((STAGE_W, STAGE_H))
)
image_label = tk.Label(inner, image=img, bg="white", bd=0)
image_label.pack(side="top")
tk.Frame(inner, bg="red", height=6).pack(fill="x")

# bottom row: text | divider | buttons
bottom = tk.Frame(inner, bg="white")
bottom.pack(side="bottom", fill="both", expand=True)   # no padx so the lines touch the border
bottom.columnconfigure(0, weight=1)
bottom.rowconfigure(0, weight=1)

text_frame = tk.Frame(bottom, bg="white")
text_frame.grid(row=0, column=0, sticky="nsew", padx=10)

joke_label = tk.Label(text_frame, text="Hello! my name is Alexa, yeah i know that's a womans name",
                      wraplength=240, font=("Arial", 12), bg="white")
joke_label.pack(expand=True, pady=(10, 5))
punchline_label = tk.Label(text_frame, text="", wraplength=240,
                           font=("Arial", 12, "bold"), bg="white")
punchline_label.pack(expand=True, pady=5)

# vertical red divider
tk.Frame(bottom, bg="red", width=8).grid(row=0, column=1, sticky="ns")

button_frame = tk.Frame(bottom, bg="white")
button_frame.grid(row=0, column=2, padx=10)

btn_opts = {"width": 12, "padx": 4, "pady": 4}
tk.Button(button_frame, text="Tell me a joke", command=tell_joke, **btn_opts).grid(row=0, column=0, padx=4, pady=4)
tk.Button(button_frame, text="Punchline", command=show_punchline, **btn_opts).grid(row=0, column=1, padx=4, pady=4)
tk.Button(button_frame, text="Destroy", command=clear_widget, **btn_opts).grid(row=1, column=0, padx=4, pady=4)
tk.Button(button_frame, text="Quit", command=root.destroy, **btn_opts).grid(row=1, column=1, padx=4, pady=4)

root.mainloop()