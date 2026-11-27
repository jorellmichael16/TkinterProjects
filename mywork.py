import os
from tkinter import *
from PIL import Image, ImageTk
from random import randint, choice
import tkinter as tk
import ctypes

def play_sound(path, alias):
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f"close {alias}", None, 0, None)
    winmm.mciSendStringW(f'open "{path}" alias {alias}', None, 0, None)
    winmm.mciSendStringW(f"play {alias}", None, 0, None)

root = Tk()
root.title("Maths Challenge")
root.geometry("400x400")
root.resizable(False, False)

# Game variables
score = 0
attempts = 0
question_num = 1
minimum = 1
maximum = 9
question_active = True

# FRAMES

menu_frame = Frame(root)
quiz_frame = Frame(root)

menu_frame.pack(fill="both", expand=True)

# MENU SCREEN

Label(
    menu_frame,
    text="Maths Challenge",
    font=("Arial", 20, "bold")
).pack(pady=20)

Label(
    menu_frame,
    text="Select Difficulty"
).pack(pady=10)

#Start Game

def start_game(difficulty):

    global minimum, maximum
    global score, attempts, question_num

    score = 0
    attempts = 0
    question_num = 1

    if difficulty == "Easy":
        minimum = 1
        maximum = 9

    elif difficulty == "Moderate":
        minimum = 10
        maximum = 99

    elif difficulty == "Advanced":
        minimum = 1000
        maximum = 9999

    menu_frame.pack_forget()
    quiz_frame.pack(fill="both", expand=True)

    score_label.config(text="Score: 0")
    new_question()


# Difficulty buttons
Button(
    menu_frame,
    text="Easy",
    width=15,
    command=lambda: start_game("Easy"),
    bg=("green")
).pack(pady=5)

Button(
    menu_frame,
    text="Moderate",
    width=15,
    command=lambda: start_game("Moderate"),
    bg=("orange")
).pack(pady=5)

Button(
    menu_frame,
    text="Advanced",
    width=15,
    command=lambda: start_game("Advanced"),
    bg=("red")
).pack(pady=5)

#Background images

# QUIZ SCREEN

score_label = Label(quiz_frame, text="Score: 0")
score_label.pack(anchor="ne", padx=10)

level_label = Label(quiz_frame, text="")
level_label.pack()

counter = Label(quiz_frame, text="")
counter.pack()

question = Label(
    quiz_frame,
    text="",
    font=("Arial", 20)
)
question.pack(pady=20)

user_input = Entry(quiz_frame)
user_input.pack()

result = Label(quiz_frame, text="")
result.pack(pady=10)

# GENERATE QUESTION

def new_question():

    global num1, num2, operation, answer
    global attempts, question_active

    num1 = randint(minimum, maximum)
    num2 = randint(minimum, maximum)

    operation = choice(["+", "-"])

    if operation == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2

    attempts = 0
    question_active = True

    counter.config(text=f"Question: {question_num}/10")

    question.config(
        text=f"{num1} {operation} {num2} = ?"
    )

    user_input.delete(0, END)
    result.config(text="")

# CHECK ANSWER

def check_answer():

    global score, attempts, question_active

    if not question_active:
        return

    try:

        user_answer = int(user_input.get())
        attempts += 1

        if user_answer == answer:

            if attempts == 1:
                score += 10
                result.config(text="Correct! +10 points")

            elif attempts == 2:
                score += 5
                result.config(text="Correct! +5 points")

            else:
                result.config(text="Correct! +0 points")

            score_label.config(text=f"Score: {score}")

            question_active = False
            root.after(1000, next_question)

        else:

            if attempts == 3:
                result.config(
                    text=f"Out of attempts! Answer: {answer}"
                 )

            else:
                play_sound(r"C:\Users\Jorell\Downloads\Codelab Assessment True\sounds3\Wrong Answer Sound effect.mp3", "wrong")
                question_active = False
                root.after(1500, next_question)

    except ValueError:
        result.config(text="Please enter a number!")

# NEXT QUESTION

def next_question():

    global question_num

    if question_num >= 10:
        finish_game()

    else:
        question_num += 1
        new_question()

# FINAL RESULTS

def finish_game():
    
    percentage = score

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    if grade == "F":
        play_sound(r"C:\Users\Jorell\Downloads\Codelab Assessment True\sounds3\Sad Trombone - Sound Effect (HD).mp3", "fail")
    else:
        play_sound(r"C:\Users\Jorell\Downloads\Codelab Assessment True\sounds3\Confetti pop with sound effect #2.mp3", "confetti")
    question.config(text="Quiz Completed!")

    counter.config(text="Final Results")

    result.config(
        text=f"Score: {score}/100\n"
             f"Percentage: {percentage}%\n"
             f"Grade: {grade}",
        font=("Arial", 14)
    )

    user_input.pack_forget()
    submit_button.pack_forget()

    restart_button.pack(pady=10)

# RESTART / MENU

def back_to_menu():

    quiz_frame.pack_forget()

    user_input.pack()
    submit_button.pack(pady=10)
    restart_button.pack_forget()

    menu_frame.pack(fill="both", expand=True)


submit_button = Button(
    quiz_frame,
    text="Submit",
    command=check_answer
)
submit_button.pack(pady=10)

restart_button = Button(
    quiz_frame,
    text="Choose Difficulty",
    command=back_to_menu
)

root.mainloop()
