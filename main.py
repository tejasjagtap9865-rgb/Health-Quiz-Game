
# # # # # # # # # # # import tkinter as tk

# # # # # # # # # # # root = tk.Tk()

# # # # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # # # root.geometry("600x400")
# # # # # # # # # # # root.configure(bg="#eaf4ff")

# # # # # # # # # # # title = tk.Label(
# # # # # # # # # # #     root,
# # # # # # # # # # #     text="HEALTH QUIZ GAME",
# # # # # # # # # # #     font=("Arial", 24, "bold"),
# # # # # # # # # # #     bg="#eaf4ff",
# # # # # # # # # # #     fg="#123456"
# # # # # # # # # # # )

# # # # # # # # # # # title.pack(pady=40)

# # # # # # # # # # # start_button = tk.Button(
# # # # # # # # # # #     root,
# # # # # # # # # # #     text="Start Quiz",
# # # # # # # # # # #     font=("Arial", 14),
# # # # # # # # # # #     bg="#2196F3",
# # # # # # # # # # #     fg="white"
# # # # # # # # # # # )

# # # # # # # # # # # start_button.pack(pady=20)

# # # # # # # # # # # root.mainloop() 

# # # # # # # # # # # import tkinter as tk

# # # # # # # # # # # root = tk.Tk()
# # # # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # # # root.geometry("600x400")
# # # # # # # # # # # root.configure(bg="#eaf4ff")

# # # # # # # # # # # def show_categories():
# # # # # # # # # # #     for widget in root.winfo_children():
# # # # # # # # # # #         widget.destroy()

# # # # # # # # # # #     title = tk.Label(
# # # # # # # # # # #         root,
# # # # # # # # # # #         text="Select Quiz Category",
# # # # # # # # # # #         font=("Arial", 22, "bold"),
# # # # # # # # # # #         bg="#eaf4ff"
# # # # # # # # # # #     )
# # # # # # # # # # #     title.pack(pady=25)

# # # # # # # # # # #     categories = [
# # # # # # # # # # #         "Nutrition",
# # # # # # # # # # #         "Fitness",
# # # # # # # # # # #         "Mental Health",
# # # # # # # # # # #         "Disease Prevention"
# # # # # # # # # # #     ]

# # # # # # # # # # #     for category in categories:
# # # # # # # # # # #         button = tk.Button(
# # # # # # # # # # #             root,
# # # # # # # # # # #             text=category,
# # # # # # # # # # #             font=("Arial", 14),
# # # # # # # # # # #             width=25
# # # # # # # # # # #         )
# # # # # # # # # # #         button.pack(pady=8)

# # # # # # # # # # # title = tk.Label(
# # # # # # # # # # #     root,
# # # # # # # # # # #     text="HEALTH QUIZ GAME",
# # # # # # # # # # #     font=("Arial", 24, "bold"),
# # # # # # # # # # #     bg="#eaf4ff",
# # # # # # # # # # #     fg="#123456"
# # # # # # # # # # # )
# # # # # # # # # # # title.pack(pady=40)

# # # # # # # # # # # start_button = tk.Button(
# # # # # # # # # # #     root,
# # # # # # # # # # #     text="Start Quiz",
# # # # # # # # # # #     font=("Arial", 14),
# # # # # # # # # # #     bg="#2196F3",
# # # # # # # # # # #     fg="white",
# # # # # # # # # # #     command=show_categories
# # # # # # # # # # # )
# # # # # # # # # # # start_button.pack(pady=20)

# # # # # # # # # # # root.mainloop()


# # # # # # # # # # import tkinter as tk
# # # # # # # # # # from tkinter import messagebox

# # # # # # # # # # root = tk.Tk()
# # # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # # root.geometry("600x450")
# # # # # # # # # # root.configure(bg="#eaf4ff")

# # # # # # # # # # questions = [
# # # # # # # # # #     {
# # # # # # # # # #         "question": "Which food group gives us energy?",
# # # # # # # # # #         "options": ["Carbohydrates", "Water", "Vitamins", "Minerals"],
# # # # # # # # # #         "answer": "Carbohydrates"
# # # # # # # # # #     },
# # # # # # # # # #     {
# # # # # # # # # #         "question": "Which vitamin is commonly found in oranges?",
# # # # # # # # # #         "options": ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"],
# # # # # # # # # #         "answer": "Vitamin C"
# # # # # # # # # #     },
# # # # # # # # # #     {
# # # # # # # # # #         "question": "Which of these is a fruit?",
# # # # # # # # # #         "options": ["Carrot", "Apple", "Potato", "Onion"],
# # # # # # # # # #         "answer": "Apple"
# # # # # # # # # #     }
# # # # # # # # # # ]

# # # # # # # # # # current_question = 0
# # # # # # # # # # score = 0
# # # # # # # # # # selected_answer = tk.StringVar()


# # # # # # # # # # def show_question():
# # # # # # # # # #     global current_question

# # # # # # # # # #     selected_answer.set("")

# # # # # # # # # #     if current_question < len(questions):
# # # # # # # # # #         q = questions[current_question]

# # # # # # # # # #         question_label.config(text=q["question"])

# # # # # # # # # #         for i in range(4):
# # # # # # # # # #             option_buttons[i].config(
# # # # # # # # # #                 text=q["options"][i],
# # # # # # # # # #                 value=q["options"][i]
# # # # # # # # # #             )
# # # # # # # # # #     else:
# # # # # # # # # #         messagebox.showinfo(
# # # # # # # # # #             "Quiz Completed",
# # # # # # # # # #             f"Your Score: {score}/{len(questions)}"
# # # # # # # # # #         )
# # # # # # # # # #         root.destroy()


# # # # # # # # # # def check_answer():
# # # # # # # # # #     global current_question, score

# # # # # # # # # #     if selected_answer.get() == "":
# # # # # # # # # #         messagebox.showwarning("Warning", "Please select an answer")
# # # # # # # # # #         return

# # # # # # # # # #     correct_answer = questions[current_question]["answer"]

# # # # # # # # # #     if selected_answer.get() == correct_answer:
# # # # # # # # # #         score += 1
# # # # # # # # # #         messagebox.showinfo("Result", "Correct Answer!")
# # # # # # # # # #     else:
# # # # # # # # # #         messagebox.showinfo(
# # # # # # # # # #             "Result",
# # # # # # # # # #             "Wrong Answer! Correct answer: " + correct_answer
# # # # # # # # # #         )

# # # # # # # # # #     current_question += 1
# # # # # # # # # #     show_question()


# # # # # # # # # # title = tk.Label(
# # # # # # # # # #     root,
# # # # # # # # # #     text="NUTRITION QUIZ",
# # # # # # # # # #     font=("Arial", 22, "bold"),
# # # # # # # # # #     bg="#eaf4ff"
# # # # # # # # # # )
# # # # # # # # # # title.pack(pady=20)

# # # # # # # # # # question_label = tk.Label(
# # # # # # # # # #     root,
# # # # # # # # # #     text="",
# # # # # # # # # #     font=("Arial", 15),
# # # # # # # # # #     bg="#eaf4ff",
# # # # # # # # # #     wraplength=500
# # # # # # # # # # )
# # # # # # # # # # question_label.pack(pady=20)

# # # # # # # # # # option_buttons = []

# # # # # # # # # # for i in range(4):
# # # # # # # # # #     button = tk.Radiobutton(
# # # # # # # # # #         root,
# # # # # # # # # #         text="",
# # # # # # # # # #         variable=selected_answer,
# # # # # # # # # #         value="",
# # # # # # # # # #         font=("Arial", 12),
# # # # # # # # # #         bg="#eaf4ff"
# # # # # # # # # #     )
# # # # # # # # # #     button.pack(anchor="w", padx=100, pady=5)
# # # # # # # # # #     option_buttons.append(button)

# # # # # # # # # # next_button = tk.Button(
# # # # # # # # # #     root,
# # # # # # # # # #     text="Next Question",
# # # # # # # # # #     font=("Arial", 13),
# # # # # # # # # #     command=check_answer
# # # # # # # # # # )
# # # # # # # # # # next_button.pack(pady=25)

# # # # # # # # # # show_question()

# # # # # # # # # # root.mainloop()

# # # # # # # # # import tkinter as tk
# # # # # # # # # from tkinter import messagebox


# # # # # # # # # root = tk.Tk()
# # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # root.geometry("680x520")
# # # # # # # # # root.configure(bg="#eef6ff")
# # # # # # # # # root.resizable(False, False)

# # # # # # # # # COLORS = {
# # # # # # # # #     "background": "#eef6ff",
# # # # # # # # #     "card": "#ffffff",
# # # # # # # # #     "primary": "#2563eb",
# # # # # # # # #     "primary_hover": "#1d4ed8",
# # # # # # # # #     "secondary": "#e8f0fe",
# # # # # # # # #     "text": "#1e293b",
# # # # # # # # #     "muted": "#64748b",
# # # # # # # # #     "correct": "#16a34a",
# # # # # # # # #     "wrong": "#dc2626",
# # # # # # # # # }

# # # # # # # # # quiz_data = {
# # # # # # # # #     "Nutrition": [
# # # # # # # # #         {
# # # # # # # # #             "question": "Which food gives us energy?",
# # # # # # # # #             "options": ["Rice", "Water", "Salt", "Oil"],
# # # # # # # # #             "answer": "Rice",
# # # # # # # # #         }
# # # # # # # # #     ],
# # # # # # # # #     "Fitness": [
# # # # # # # # #         {
# # # # # # # # #             "question": "Which activity improves fitness?",
# # # # # # # # #             "options": ["Walking", "Sleeping", "Watching TV", "Sitting"],
# # # # # # # # #             "answer": "Walking",
# # # # # # # # #         }
# # # # # # # # #     ],
# # # # # # # # #     "Mental Health": [
# # # # # # # # #         {
# # # # # # # # #             "question": "Which activity can help manage stress?",
# # # # # # # # #             "options": ["Meditation", "Skipping sleep", "Overworking", "Worrying"],
# # # # # # # # #             "answer": "Meditation",
# # # # # # # # #         }
# # # # # # # # #     ],
# # # # # # # # # }

# # # # # # # # # questions = []
# # # # # # # # # current_question = 0
# # # # # # # # # score = 0
# # # # # # # # # selected_answer = tk.StringVar()


# # # # # # # # # def clear_screen():
# # # # # # # # #     for widget in root.winfo_children():
# # # # # # # # #         widget.destroy()


# # # # # # # # # def create_header(title):
# # # # # # # # #     header = tk.Frame(root, bg=COLORS["background"])
# # # # # # # # #     header.pack(fill="x", padx=40, pady=(24, 10))

# # # # # # # # #     tk.Label(
# # # # # # # # #         header,
# # # # # # # # #         text="HEALTH QUIZ",
# # # # # # # # #         font=("Segoe UI", 14, "bold"),
# # # # # # # # #         bg=COLORS["background"],
# # # # # # # # #         fg=COLORS["primary"],
# # # # # # # # #     ).pack(anchor="w")

# # # # # # # # #     tk.Label(
# # # # # # # # #         header,
# # # # # # # # #         text=title,
# # # # # # # # #         font=("Segoe UI", 24, "bold"),
# # # # # # # # #         bg=COLORS["background"],
# # # # # # # # #         fg=COLORS["text"],
# # # # # # # # #     ).pack(anchor="w", pady=(2, 0))


# # # # # # # # # def show_categories():
# # # # # # # # #     clear_screen()
# # # # # # # # #     create_header("Choose a category")

# # # # # # # # #     card = tk.Frame(
# # # # # # # # #         root,
# # # # # # # # #         bg=COLORS["card"],
# # # # # # # # #         highlightbackground="#dbeafe",
# # # # # # # # #         highlightthickness=1,
# # # # # # # # #     )
# # # # # # # # #     card.pack(fill="both", expand=True, padx=55, pady=(15, 40))

# # # # # # # # #     tk.Label(
# # # # # # # # #         card,
# # # # # # # # #         text="Test your knowledge",
# # # # # # # # #         font=("Segoe UI", 13),
# # # # # # # # #         bg=COLORS["card"],
# # # # # # # # #         fg=COLORS["muted"],
# # # # # # # # #     ).pack(pady=(24, 14))

# # # # # # # # #     for category in quiz_data:
# # # # # # # # #         button = tk.Button(
# # # # # # # # #             card,
# # # # # # # # #             text=category,
# # # # # # # # #             font=("Segoe UI", 14, "bold"),
# # # # # # # # #             width=34,
# # # # # # # # #             height=2,
# # # # # # # # #             bd=0,
# # # # # # # # #             bg=COLORS["secondary"],
# # # # # # # # #             fg=COLORS["text"],
# # # # # # # # #             activebackground="#dbeafe",
# # # # # # # # #             activeforeground=COLORS["text"],
# # # # # # # # #             cursor="hand2",
# # # # # # # # #             command=lambda c=category: start_quiz(c),
# # # # # # # # #         )
# # # # # # # # #         button.pack(pady=6)

# # # # # # # # #         button.bind("<Enter>", lambda event, b=button: b.configure(bg="#dbeafe"))
# # # # # # # # #         button.bind("<Leave>", lambda event, b=button: b.configure(bg=COLORS["secondary"]))


# # # # # # # # # def start_quiz(category):
# # # # # # # # #     global questions, current_question, score
# # # # # # # # #     questions = quiz_data[category]
# # # # # # # # #     current_question = 0
# # # # # # # # #     score = 0
# # # # # # # # #     show_question()


# # # # # # # # # def show_question():
# # # # # # # # #     clear_screen()
# # # # # # # # #     selected_answer.set("")

# # # # # # # # #     question = questions[current_question]
# # # # # # # # #     create_header("Health Knowledge")

# # # # # # # # #     progress = tk.Frame(root, bg=COLORS["background"])
# # # # # # # # #     progress.pack(fill="x", padx=55, pady=(4, 10))

# # # # # # # # #     tk.Label(
# # # # # # # # #         progress,
# # # # # # # # #         text=f"Question {current_question + 1} of {len(questions)}",
# # # # # # # # #         font=("Segoe UI", 11, "bold"),
# # # # # # # # #         bg=COLORS["background"],
# # # # # # # # #         fg=COLORS["muted"],
# # # # # # # # #     ).pack(anchor="w")

# # # # # # # # #     track = tk.Frame(progress, bg="#dbeafe", height=8)
# # # # # # # # #     track.pack(fill="x", pady=(7, 0))
# # # # # # # # #     tk.Frame(
# # # # # # # # #         track,
# # # # # # # # #         bg=COLORS["primary"],
# # # # # # # # #         width=int(570 * (current_question + 1) / len(questions)),
# # # # # # # # #         height=8,
# # # # # # # # #     ).pack(side="left")

# # # # # # # # #     card = tk.Frame(
# # # # # # # # #         root,
# # # # # # # # #         bg=COLORS["card"],
# # # # # # # # #         highlightbackground="#dbeafe",
# # # # # # # # #         highlightthickness=1,
# # # # # # # # #     )
# # # # # # # # #     card.pack(fill="both", expand=True, padx=55, pady=(8, 32))

# # # # # # # # #     tk.Label(
# # # # # # # # #         card,
# # # # # # # # #         text=question["question"],
# # # # # # # # #         font=("Segoe UI", 17, "bold"),
# # # # # # # # #         bg=COLORS["card"],
# # # # # # # # #         fg=COLORS["text"],
# # # # # # # # #         wraplength=520,
# # # # # # # # #         justify="center",
# # # # # # # # #     ).pack(pady=(26, 18), padx=25)

# # # # # # # # #     for option in question["options"]:
# # # # # # # # #         tk.Radiobutton(
# # # # # # # # #             card,
# # # # # # # # #             text=option,
# # # # # # # # #             variable=selected_answer,
# # # # # # # # #             value=option,
# # # # # # # # #             font=("Segoe UI", 13),
# # # # # # # # #             bg=COLORS["card"],
# # # # # # # # #             fg=COLORS["text"],
# # # # # # # # #             selectcolor=COLORS["card"],
# # # # # # # # #             activebackground=COLORS["card"],
# # # # # # # # #             activeforeground=COLORS["text"],
# # # # # # # # #             padx=12,
# # # # # # # # #             pady=6,
# # # # # # # # #         ).pack(anchor="w", padx=120, pady=3)

# # # # # # # # #     submit = tk.Button(
# # # # # # # # #         card,
# # # # # # # # #         text="Submit Answer  ->",
# # # # # # # # #         font=("Segoe UI", 13, "bold"),
# # # # # # # # #         width=20,
# # # # # # # # #         height=2,
# # # # # # # # #         bd=0,
# # # # # # # # #         bg=COLORS["primary"],
# # # # # # # # #         fg="white",
# # # # # # # # #         activebackground=COLORS["primary_hover"],
# # # # # # # # #         activeforeground="white",
# # # # # # # # #         cursor="hand2",
# # # # # # # # #         command=check_answer,
# # # # # # # # #     )
# # # # # # # # #     submit.pack(pady=(16, 24))
# # # # # # # # #     submit.bind("<Enter>", lambda event: submit.configure(bg=COLORS["primary_hover"]))
# # # # # # # # #     submit.bind("<Leave>", lambda event: submit.configure(bg=COLORS["primary"]))


# # # # # # # # # def check_answer():
# # # # # # # # #     global current_question, score

# # # # # # # # #     if selected_answer.get() == "":
# # # # # # # # #         messagebox.showwarning("Warning", "Please select an answer")
# # # # # # # # #         return

# # # # # # # # #     question = questions[current_question]
# # # # # # # # #     correct_answer = question["answer"]

# # # # # # # # #     if selected_answer.get() == correct_answer:
# # # # # # # # #         score += 1
# # # # # # # # #         messagebox.showinfo("Result", "Correct Answer!")
# # # # # # # # #     else:
# # # # # # # # #         messagebox.showinfo(
# # # # # # # # #             "Result",
# # # # # # # # #             "Wrong Answer! Correct answer: " + correct_answer,
# # # # # # # # #         )

# # # # # # # # #     current_question += 1
# # # # # # # # #     if current_question < len(questions):
# # # # # # # # #         show_question()
# # # # # # # # #     else:
# # # # # # # # #         messagebox.showinfo(
# # # # # # # # #             "Quiz Completed",
# # # # # # # # #             f"Your Score: {score}/{len(questions)}",
# # # # # # # # #         )
# # # # # # # # #         show_categories()


# # # # # # # # # show_categories()
# # # # # # # # # root.mainloop()

# # # # # # # # # import random
# # # # # # # # # import tkinter as tk

# # # # # # # # # BG, CARD, INK, MUTED = "#f0f7f4", "#ffffff", "#12322b", "#5b746d"
# # # # # # # # # MAIN, DARK, SOFT = "#0f766e", "#115e59", "#dcefe9"
# # # # # # # # # GOOD, BAD = "#15803d", "#b91c1c"
# # # # # # # # # FONT = "Segoe UI"

# # # # # # # # # # Each entry: (question, [options], correct answer)
# # # # # # # # # QUIZ = {
# # # # # # # # #     "Nutrition": [
# # # # # # # # #         ("Which food is a main source of energy?", ["Rice", "Water", "Salt", "Black coffee"], "Rice"),
# # # # # # # # #         ("Which vitamin are oranges rich in?", ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"], "Vitamin C"),
# # # # # # # # #         ("Which nutrient helps build muscle?", ["Protein", "Salt", "Water", "Caffeine"], "Protein"),
# # # # # # # # #     ],
# # # # # # # # #     "Fitness": [
# # # # # # # # #         ("Which activity improves fitness?", ["Brisk walking", "Sleeping", "Watching TV", "Sitting"], "Brisk walking"),
# # # # # # # # #         ("What should you do before hard exercise?", ["Warm up", "Eat a heavy meal", "Hold your breath", "Take a nap"], "Warm up"),
# # # # # # # # #         ("Which exercise mainly builds strength?", ["Push-ups", "Reading", "Deep breathing", "Typing"], "Push-ups"),
# # # # # # # # #     ],
# # # # # # # # #     "Mental Health": [
# # # # # # # # #         ("Which activity can help manage stress?", ["Meditation", "Skipping sleep", "Overworking", "Bottling it up"], "Meditation"),
# # # # # # # # #         ("What helps when you feel overwhelmed?", ["Talking to someone you trust", "Staying up all night", "Skipping meals", "Avoiding everyone"], "Talking to someone you trust"),
# # # # # # # # #         ("How much sleep do most adults need?", ["7 or more hours", "3 hours", "4 hours", "None on busy days"], "7 or more hours"),
# # # # # # # # #     ],
# # # # # # # # #     "Disease Prevention": [
# # # # # # # # #         ("Which habit helps stop germs spreading?", ["Washing hands", "Sharing towels", "Skipping baths", "Touching your face"], "Washing hands"),
# # # # # # # # #         ("What protects against measles?", ["Vaccination", "Antibiotics", "Vitamin K", "Cold water"], "Vaccination"),
# # # # # # # # #         ("How can you reduce mosquito bites?", ["Use a mosquito net", "Keep standing water", "Leave windows open at dusk", "Wear shorts at night"], "Use a mosquito net"),
# # # # # # # # #     ],
# # # # # # # # # }

# # # # # # # # # root = tk.Tk()
# # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # root.geometry("700x640")
# # # # # # # # # root.minsize(640, 600)
# # # # # # # # # root.configure(bg=BG)

# # # # # # # # # category, questions, index, history = "", [], 0, []


# # # # # # # # # def clear(title, subtitle):
# # # # # # # # #     for widget in root.winfo_children():
# # # # # # # # #         widget.destroy()
# # # # # # # # #     label(root, title, 24, True).pack(anchor="w", padx=40, pady=(24, 0))
# # # # # # # # #     label(root, subtitle, 12, color=MUTED).pack(anchor="w", padx=40, pady=(0, 12))


# # # # # # # # # def label(parent, text, size, bold=False, color=INK, **extra):
# # # # # # # # #     return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
# # # # # # # # #                     font=(FONT, size, "bold" if bold else "normal"), **extra)


# # # # # # # # # def button(parent, text, command, primary=False):
# # # # # # # # #     """A Label used as a button, so the colours also show on macOS."""
# # # # # # # # #     normal, hover = (MAIN, DARK) if primary else (SOFT, "#c5e4da")
# # # # # # # # #     b = tk.Label(parent, text=text, bg=normal, fg="white" if primary else INK,
# # # # # # # # #                  font=(FONT, 13, "bold"), pady=11, padx=20, cursor="hand2",
# # # # # # # # #                  takefocus=1, highlightthickness=2,
# # # # # # # # #                  highlightbackground=parent["bg"], highlightcolor=INK)
# # # # # # # # #     for event in ("<Button-1>", "<Return>", "<space>"):
# # # # # # # # #         b.bind(event, lambda e: command())
# # # # # # # # #     b.bind("<Enter>", lambda e: b.config(bg=hover))
# # # # # # # # #     b.bind("<Leave>", lambda e: b.config(bg=normal))
# # # # # # # # #     return b


# # # # # # # # # def show_categories():
# # # # # # # # #     clear("Health Quiz", "Choose a category to begin.")
# # # # # # # # #     for name, items in QUIZ.items():
# # # # # # # # #         button(root, f"{name}  ({len(items)} questions)",
# # # # # # # # #                lambda n=name: start(n)).pack(fill="x", padx=40, pady=6)


# # # # # # # # # def start(name):
# # # # # # # # #     global category, questions, index, history
# # # # # # # # #     category = name
# # # # # # # # #     questions = random.sample(QUIZ[name], len(QUIZ[name]))
# # # # # # # # #     index, history = 0, []
# # # # # # # # #     show_question()


# # # # # # # # # def show_question():
# # # # # # # # #     text, options, answer = questions[index]
# # # # # # # # #     clear(category, f"Question {index + 1} of {len(questions)}")

# # # # # # # # #     bar = tk.Canvas(root, height=8, bg=SOFT, highlightthickness=0)
# # # # # # # # #     bar.pack(fill="x", padx=40)
# # # # # # # # #     done = (index + 1) / len(questions)
# # # # # # # # #     bar.bind("<Configure>", lambda e: (bar.delete("all"),
# # # # # # # # #              bar.create_rectangle(0, 0, e.width * done, 8, fill=MAIN, width=0)))

# # # # # # # # #     label(root, text, 16, True, wraplength=600, justify="left").pack(
# # # # # # # # #         anchor="w", padx=40, pady=18)

# # # # # # # # #     choice = tk.StringVar(value="none")
# # # # # # # # #     radios = []
# # # # # # # # #     for option in random.sample(options, len(options)):
# # # # # # # # #         r = tk.Radiobutton(root, text=option, value=option, variable=choice,
# # # # # # # # #                            font=(FONT, 13), bg=CARD, fg=INK, selectcolor=CARD,
# # # # # # # # #                            activebackground=SOFT, disabledforeground=MUTED,
# # # # # # # # #                            anchor="w", padx=14, pady=8)
# # # # # # # # #         r.pack(fill="x", padx=40, pady=3)
# # # # # # # # #         radios.append(r)

# # # # # # # # #     feedback = label(root, "", 12, True, wraplength=600)
# # # # # # # # #     feedback.pack(pady=10)
# # # # # # # # #     answered = [False]

# # # # # # # # #     def submit():
# # # # # # # # #         global index
# # # # # # # # #         if answered[0]:                       # second click: move on
# # # # # # # # #             index += 1
# # # # # # # # #             show_question() if index < len(questions) else show_result()
# # # # # # # # #             return
# # # # # # # # #         picked = choice.get()
# # # # # # # # #         if picked == "none":
# # # # # # # # #             feedback.config(text="Choose an answer first.", fg=BAD)
# # # # # # # # #             return
# # # # # # # # #         answered[0] = True
# # # # # # # # #         history.append((text, picked, answer))
# # # # # # # # #         for r in radios:
# # # # # # # # #             r.config(state="disabled")
# # # # # # # # #         right = picked == answer
# # # # # # # # #         feedback.config(text="Correct!" if right else f"Not quite. The answer is {answer}.",
# # # # # # # # #                         fg=GOOD if right else BAD)
# # # # # # # # #         action.config(text="Next question" if index + 1 < len(questions) else "See result")

# # # # # # # # #     action = button(root, "Check answer", submit, primary=True)
# # # # # # # # #     action.pack(pady=4)


# # # # # # # # # def show_result():
# # # # # # # # #     score = sum(picked == answer for _, picked, answer in history)
# # # # # # # # #     percent = round(100 * score / len(history))
# # # # # # # # #     message = ("Excellent work!" if percent >= 80
# # # # # # # # #                else "Good effort!" if percent >= 50
# # # # # # # # #                else "Keep practising!")
# # # # # # # # #     clear("Your result", category)

# # # # # # # # #     label(root, f"{score}/{len(history)}", 44, True, MAIN).pack()
# # # # # # # # #     label(root, f"{percent}%. {message}", 14, True).pack(pady=(0, 10))

# # # # # # # # #     # Buttons are packed first at the bottom so they are never cut off
# # # # # # # # #     row = tk.Frame(root, bg=BG)
# # # # # # # # #     row.pack(side="bottom", pady=16)
# # # # # # # # #     button(row, "Try again", lambda: start(category), True).pack(side="left", padx=6)
# # # # # # # # #     button(row, "Choose category", show_categories).pack(side="left", padx=6)

# # # # # # # # #     review = tk.Text(root, font=(FONT, 11), bg=CARD, fg=INK, wrap="word",
# # # # # # # # #                      bd=0, padx=14, pady=10, height=8)
# # # # # # # # #     review.pack(fill="both", expand=True, padx=40)
# # # # # # # # #     review.tag_config("good", foreground=GOOD)
# # # # # # # # #     review.tag_config("bad", foreground=BAD)
# # # # # # # # #     for number, (text, picked, answer) in enumerate(history, 1):
# # # # # # # # #         right = picked == answer
# # # # # # # # #         review.insert("end", f"{number}. {text}\n")
# # # # # # # # #         review.insert("end", f"Your answer: {picked}\n", "good" if right else "bad")
# # # # # # # # #         if not right:
# # # # # # # # #             review.insert("end", f"Correct answer: {answer}\n", "good")
# # # # # # # # #         review.insert("end", "\n")
# # # # # # # # #     review.config(state="disabled")


# # # # # # # # # show_categories()
# # # # # # # # # root.mainloop()

# # # # # # # # # import random
# # # # # # # # # import tkinter as tk

# # # # # # # # # BG, CARD, INK, MUTED = "#f0f7f4", "#ffffff", "#12322b", "#5b746d"
# # # # # # # # # MAIN, DARK, SOFT = "#0f766e", "#115e59", "#dcefe9"
# # # # # # # # # GOOD, BAD = "#15803d", "#b91c1c"
# # # # # # # # # FONT = "Segoe UI"

# # # # # # # # # # Each entry: (question, [options], correct answer)
# # # # # # # # # QUIZ = {
# # # # # # # # #     "Nutrition": [
# # # # # # # # #         ("Which food is a main source of energy?", ["Rice", "Water", "Salt", "Black coffee"], "Rice"),
# # # # # # # # #         ("Which vitamin are oranges rich in?", ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"], "Vitamin C"),
# # # # # # # # #         ("Which nutrient helps build muscle?", ["Protein", "Salt", "Water", "Caffeine"], "Protein"),
# # # # # # # # #     ],
# # # # # # # # #     "Fitness": [
# # # # # # # # #         ("Which activity improves fitness?", ["Brisk walking", "Sleeping", "Watching TV", "Sitting"], "Brisk walking"),
# # # # # # # # #         ("What should you do before hard exercise?", ["Warm up", "Eat a heavy meal", "Hold your breath", "Take a nap"], "Warm up"),
# # # # # # # # #         ("Which exercise mainly builds strength?", ["Push-ups", "Reading", "Deep breathing", "Typing"], "Push-ups"),
# # # # # # # # #     ],
# # # # # # # # #     "Mental Health": [
# # # # # # # # #         ("Which activity can help manage stress?", ["Meditation", "Skipping sleep", "Overworking", "Bottling it up"], "Meditation"),
# # # # # # # # #         ("What helps when you feel overwhelmed?", ["Talking to someone you trust", "Staying up all night", "Skipping meals", "Avoiding everyone"], "Talking to someone you trust"),
# # # # # # # # #         ("How much sleep do most adults need?", ["7 or more hours", "3 hours", "4 hours", "None on busy days"], "7 or more hours"),
# # # # # # # # #     ],
# # # # # # # # #     "Disease Prevention": [
# # # # # # # # #         ("Which habit helps stop germs spreading?", ["Washing hands", "Sharing towels", "Skipping baths", "Touching your face"], "Washing hands"),
# # # # # # # # #         ("What protects against measles?", ["Vaccination", "Antibiotics", "Vitamin K", "Cold water"], "Vaccination"),
# # # # # # # # #         ("How can you reduce mosquito bites?", ["Use a mosquito net", "Keep standing water", "Leave windows open at dusk", "Wear shorts at night"], "Use a mosquito net"),
# # # # # # # # #     ],
# # # # # # # # # }

# # # # # # # # # root = tk.Tk()
# # # # # # # # # root.title("Health Quiz Game")
# # # # # # # # # root.geometry("700x640")
# # # # # # # # # root.minsize(640, 600)
# # # # # # # # # root.configure(bg=BG)

# # # # # # # # # category, questions, index, history = "", [], 0, []


# # # # # # # # # def clear(title, subtitle):
# # # # # # # # #     for widget in root.winfo_children():
# # # # # # # # #         widget.destroy()
# # # # # # # # #     label(root, title, 24, True).pack(anchor="w", padx=40, pady=(24, 0))
# # # # # # # # #     label(root, subtitle, 12, color=MUTED).pack(anchor="w", padx=40, pady=(0, 12))


# # # # # # # # # def label(parent, text, size, bold=False, color=INK, **extra):
# # # # # # # # #     return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
# # # # # # # # #                     font=(FONT, size, "bold" if bold else "normal"), **extra)


# # # # # # # # # def button(parent, text, command, primary=False):
# # # # # # # # #     """A Label used as a button, so the colours also show on macOS."""
# # # # # # # # #     normal, hover = (MAIN, DARK) if primary else (SOFT, "#c5e4da")
# # # # # # # # #     b = tk.Label(parent, text=text, bg=normal, fg="white" if primary else INK,
# # # # # # # # #                  font=(FONT, 13, "bold"), pady=11, padx=20, cursor="hand2",
# # # # # # # # #                  takefocus=1, highlightthickness=2,
# # # # # # # # #                  highlightbackground=parent["bg"], highlightcolor=INK)
# # # # # # # # #     for event in ("<Button-1>", "<Return>", "<space>"):
# # # # # # # # #         b.bind(event, lambda e: command())
# # # # # # # # #     b.bind("<Enter>", lambda e: b.config(bg=hover))
# # # # # # # # #     b.bind("<Leave>", lambda e: b.config(bg=normal))
# # # # # # # # #     return b


# # # # # # # # # def show_categories():
# # # # # # # # #     clear("Health Quiz", "Choose a category to begin.")
# # # # # # # # #     for name, items in QUIZ.items():
# # # # # # # # #         button(root, f"{name}  ({len(items)} questions)",
# # # # # # # # #                lambda n=name: start(n)).pack(fill="x", padx=40, pady=6)


# # # # # # # # # def start(name):
# # # # # # # # #     global category, questions, index, history
# # # # # # # # #     category = name
# # # # # # # # #     questions = random.sample(QUIZ[name], len(QUIZ[name]))
# # # # # # # # #     index, history = 0, []
# # # # # # # # #     show_question()


# # # # # # # # # def show_question():
# # # # # # # # #     text, options, answer = questions[index]
# # # # # # # # #     clear(category, f"Question {index + 1} of {len(questions)}")

# # # # # # # # #     bar = tk.Canvas(root, height=8, bg=SOFT, highlightthickness=0)
# # # # # # # # #     bar.pack(fill="x", padx=40)
# # # # # # # # #     done = (index + 1) / len(questions)
# # # # # # # # #     bar.bind("<Configure>", lambda e: (bar.delete("all"),
# # # # # # # # #              bar.create_rectangle(0, 0, e.width * done, 8, fill=MAIN, width=0)))

# # # # # # # # #     label(root, text, 16, True, wraplength=600, justify="left").pack(
# # # # # # # # #         anchor="w", padx=40, pady=18)

# # # # # # # # #     choice = tk.StringVar(value="none")
# # # # # # # # #     radios = []
# # # # # # # # #     for option in random.sample(options, len(options)):
# # # # # # # # #         r = tk.Radiobutton(root, text=option, value=option, variable=choice,
# # # # # # # # #                            font=(FONT, 13), bg=CARD, fg=INK, selectcolor=CARD,
# # # # # # # # #                            activebackground=SOFT, disabledforeground=MUTED,
# # # # # # # # #                            anchor="w", padx=14, pady=8)
# # # # # # # # #         r.pack(fill="x", padx=40, pady=3)
# # # # # # # # #         radios.append(r)

# # # # # # # # #     feedback = label(root, "", 12, True, wraplength=600)
# # # # # # # # #     feedback.pack(pady=10)
# # # # # # # # #     answered = [False]

# # # # # # # # #     def submit():
# # # # # # # # #         global index
# # # # # # # # #         if answered[0]:                       # second click: move on
# # # # # # # # #             index += 1
# # # # # # # # #             show_question() if index < len(questions) else show_result()
# # # # # # # # #             return
# # # # # # # # #         picked = choice.get()
# # # # # # # # #         if picked == "none":
# # # # # # # # #             feedback.config(text="Choose an answer first.", fg=BAD)
# # # # # # # # #             return
# # # # # # # # #         answered[0] = True
# # # # # # # # #         history.append((text, picked, answer))
# # # # # # # # #         for r in radios:
# # # # # # # # #             r.config(state="disabled")
# # # # # # # # #         right = picked == answer
# # # # # # # # #         feedback.config(text="Correct!" if right else f"Not quite. The answer is {answer}.",
# # # # # # # # #                         fg=GOOD if right else BAD)
# # # # # # # # #         action.config(text="Next question" if index + 1 < len(questions) else "See result")

# # # # # # # # #     action = button(root, "Check answer", submit, primary=True)
# # # # # # # # #     action.pack(pady=4)


# # # # # # # # # def show_result():
# # # # # # # # #     score = sum(picked == answer for _, picked, answer in history)
# # # # # # # # #     percent = round(100 * score / len(history))
# # # # # # # # #     message = ("Excellent work!" if percent >= 80
# # # # # # # # #                else "Good effort!" if percent >= 50
# # # # # # # # #                else "Keep practising!")
# # # # # # # # #     clear("Your result", category)

# # # # # # # # #     label(root, f"{score}/{len(history)}", 44, True, MAIN).pack()
# # # # # # # # #     label(root, f"{percent}%. {message}", 14, True).pack(pady=(0, 10))

# # # # # # # # #     # Buttons are packed first at the bottom so they are never cut off
# # # # # # # # #     row = tk.Frame(root, bg=BG)
# # # # # # # # #     row.pack(side="bottom", pady=16)
# # # # # # # # #     button(row, "Try again", lambda: start(category), True).pack(side="left", padx=6)
# # # # # # # # #     button(row, "Choose category", show_categories).pack(side="left", padx=6)

# # # # # # # # #     review = tk.Text(root, font=(FONT, 11), bg=CARD, fg=INK, wrap="word",
# # # # # # # # #                      bd=0, padx=14, pady=10, height=8)
# # # # # # # # #     review.pack(fill="both", expand=True, padx=40)
# # # # # # # # #     review.tag_config("good", foreground=GOOD)
# # # # # # # # #     review.tag_config("bad", foreground=BAD)
# # # # # # # # #     for number, (text, picked, answer) in enumerate(history, 1):
# # # # # # # # #         right = picked == answer
# # # # # # # # #         review.insert("end", f"{number}. {text}\n")
# # # # # # # # #         review.insert("end", f"Your answer: {picked}\n", "good" if right else "bad")
# # # # # # # # #         if not right:
# # # # # # # # #             review.insert("end", f"Correct answer: {answer}\n", "good")
# # # # # # # # #         review.insert("end", "\n")
# # # # # # # # #     review.config(state="disabled")


# # # # # # # # # show_categories()
# # # # # # # # # root.mainloop()


# # # # # # # # import tkinter as tk
# # # # # # # # from tkinter import messagebox

# # # # # # # # # ---------------- MAIN WINDOW ----------------

# # # # # # # # root = tk.Tk()
# # # # # # # # root.title("Health Quiz Game")
# # # # # # # # root.geometry("900x650")
# # # # # # # # root.minsize(750, 550)
# # # # # # # # root.configure(bg="#F0F5FF")

# # # # # # # # BLUE = "#2563EB"
# # # # # # # # DARK = "#172554"
# # # # # # # # LIGHT = "#F0F5FF"
# # # # # # # # WHITE = "#FFFFFF"
# # # # # # # # GREEN = "#16A34A"

# # # # # # # # # ---------------- QUIZ DATA ----------------

# # # # # # # # quiz_data = {
# # # # # # # #     "Nutrition": [
# # # # # # # #         {
# # # # # # # #             "question": "Which food group gives us energy?",
# # # # # # # #             "options": ["Carbohydrates", "Vitamins", "Minerals", "Water"],
# # # # # # # #             "answer": "Carbohydrates"
# # # # # # # #         },
# # # # # # # #         {
# # # # # # # #             "question": "Which vitamin is commonly found in oranges?",
# # # # # # # #             "options": ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"],
# # # # # # # #             "answer": "Vitamin C"
# # # # # # # #         },
# # # # # # # #         {
# # # # # # # #             "question": "Which one is a fruit?",
# # # # # # # #             "options": ["Carrot", "Apple", "Potato", "Onion"],
# # # # # # # #             "answer": "Apple"
# # # # # # # #         }
# # # # # # # #     ],

# # # # # # # #     "Fitness": [
# # # # # # # #         {
# # # # # # # #             "question": "Which activity improves fitness?",
# # # # # # # #             "options": ["Walking", "Watching TV", "Sitting", "Sleeping"],
# # # # # # # #             "answer": "Walking"
# # # # # # # #         },
# # # # # # # #         {
# # # # # # # #             "question": "Which activity improves flexibility?",
# # # # # # # #             "options": ["Yoga", "Gaming", "Watching TV", "Sitting"],
# # # # # # # #             "answer": "Yoga"
# # # # # # # #         }
# # # # # # # #     ],

# # # # # # # #     "Mental Health": [
# # # # # # # #         {
# # # # # # # #             "question": "Which activity can help manage stress?",
# # # # # # # #             "options": ["Meditation", "Overworking", "Skipping sleep", "Worrying"],
# # # # # # # #             "answer": "Meditation"
# # # # # # # #         },
# # # # # # # #         {
# # # # # # # #             "question": "Which habit supports mental well-being?",
# # # # # # # #             "options": ["Good sleep", "No breaks", "Isolation", "Overworking"],
# # # # # # # #             "answer": "Good sleep"
# # # # # # # #         }
# # # # # # # #     ],

# # # # # # # #     "Disease Prevention": [
# # # # # # # #         {
# # # # # # # #             "question": "What helps prevent the spread of germs?",
# # # # # # # #             "options": ["Handwashing", "Dirty hands", "Sharing towels", "Ignoring hygiene"],
# # # # # # # #             "answer": "Handwashing"
# # # # # # # #         },
# # # # # # # #         {
# # # # # # # #             "question": "What should we do before eating?",
# # # # # # # #             "options": ["Wash hands", "Touch dirty objects", "Skip cleaning", "Nothing"],
# # # # # # # #             "answer": "Wash hands"
# # # # # # # #         }
# # # # # # # #     ]
# # # # # # # # }

# # # # # # # # # ---------------- VARIABLES ----------------

# # # # # # # # current_category = ""
# # # # # # # # questions = []
# # # # # # # # question_index = 0
# # # # # # # # score = 0
# # # # # # # # selected_answer = tk.StringVar()

# # # # # # # # # ---------------- SCREEN FUNCTIONS ----------------

# # # # # # # # def clear_screen():
# # # # # # # #     for widget in root.winfo_children():
# # # # # # # #         widget.destroy()


# # # # # # # # def heading(title, subtitle):
# # # # # # # #     tk.Label(
# # # # # # # #         root,
# # # # # # # #         text=title,
# # # # # # # #         font=("Arial", 27, "bold"),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg=DARK
# # # # # # # #     ).pack(pady=(25, 5))

# # # # # # # #     tk.Label(
# # # # # # # #         root,
# # # # # # # #         text=subtitle,
# # # # # # # #         font=("Arial", 11),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg="#64748B"
# # # # # # # #     ).pack(pady=(0, 20))


# # # # # # # # # ---------------- HOME SCREEN ----------------

# # # # # # # # def home_screen():
# # # # # # # #     clear_screen()

# # # # # # # #     header = tk.Frame(root, bg=BLUE, height=65)
# # # # # # # #     header.pack(fill="x")

# # # # # # # #     tk.Label(
# # # # # # # #         header,
# # # # # # # #         text="♥  HEALTH QUIZ GAME",
# # # # # # # #         font=("Arial", 19, "bold"),
# # # # # # # #         bg=BLUE,
# # # # # # # #         fg=WHITE
# # # # # # # #     ).pack(pady=17)

# # # # # # # #     heading(
# # # # # # # #         "Welcome to Health Quiz!",
# # # # # # # #         "Learn about health while enjoying a fun quiz."
# # # # # # # #     )

# # # # # # # #     card = tk.Frame(root, bg=WHITE, padx=35, pady=30)
# # # # # # # #     card.pack(padx=100, pady=20, fill="x")

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text="Your Health, Your Knowledge!",
# # # # # # # #         font=("Arial", 20, "bold"),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg=DARK
# # # # # # # #     ).pack(pady=10)

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text="Explore health topics, answer questions\nand improve your knowledge.",
# # # # # # # #         font=("Arial", 12),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg="#64748B",
# # # # # # # #         justify="center"
# # # # # # # #     ).pack(pady=12)

# # # # # # # #     tk.Button(
# # # # # # # #         card,
# # # # # # # #         text="START QUIZ  →",
# # # # # # # #         font=("Arial", 14, "bold"),
# # # # # # # #         bg=BLUE,
# # # # # # # #         fg=WHITE,
# # # # # # # #         activebackground="#1D4ED8",
# # # # # # # #         activeforeground=WHITE,
# # # # # # # #         relief="flat",
# # # # # # # #         cursor="hand2",
# # # # # # # #         padx=35,
# # # # # # # #         pady=12,
# # # # # # # #         command=category_screen
# # # # # # # #     ).pack(pady=20)

# # # # # # # #     tk.Label(
# # # # # # # #         root,
# # # # # # # #         text="Healthy Learning • Smart Living",
# # # # # # # #         font=("Arial", 10),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg="#64748B"
# # # # # # # #     ).pack(side="bottom", pady=20)


# # # # # # # # # ---------------- CATEGORY SCREEN ----------------

# # # # # # # # def category_screen():
# # # # # # # #     clear_screen()

# # # # # # # #     heading(
# # # # # # # #         "Choose Your Category",
# # # # # # # #         "Select a topic to start your quiz."
# # # # # # # #     )

# # # # # # # #     categories = [
# # # # # # # #         ("🥗  Nutrition", "Nutrition", "#DBEAFE"),
# # # # # # # #         ("🏃  Fitness", "Fitness", "#DCFCE7"),
# # # # # # # #         ("🧠  Mental Health", "Mental Health", "#EDE9FE"),
# # # # # # # #         ("🛡  Disease Prevention", "Disease Prevention", "#FEF3C7")
# # # # # # # #     ]

# # # # # # # #     for display_name, category, color in categories:
# # # # # # # #         card = tk.Frame(
# # # # # # # #             root,
# # # # # # # #             bg=color,
# # # # # # # #             padx=20,
# # # # # # # #             pady=14
# # # # # # # #         )
# # # # # # # #         card.pack(fill="x", padx=150, pady=7)

# # # # # # # #         tk.Button(
# # # # # # # #             card,
# # # # # # # #             text=display_name,
# # # # # # # #             font=("Arial", 14, "bold"),
# # # # # # # #             bg=color,
# # # # # # # #             fg=DARK,
# # # # # # # #             relief="flat",
# # # # # # # #             cursor="hand2",
# # # # # # # #             command=lambda c=category: start_quiz(c)
# # # # # # # #         ).pack(fill="x")


# # # # # # # # # ---------------- START QUIZ ----------------

# # # # # # # # def start_quiz(category):
# # # # # # # #     global current_category, questions
# # # # # # # #     global question_index, score

# # # # # # # #     current_category = category
# # # # # # # #     questions = quiz_data[category]
# # # # # # # #     question_index = 0
# # # # # # # #     score = 0

# # # # # # # #     show_question()


# # # # # # # # # ---------------- QUESTION SCREEN ----------------

# # # # # # # # def show_question():
# # # # # # # #     clear_screen()
# # # # # # # #     selected_answer.set("")

# # # # # # # #     q = questions[question_index]

# # # # # # # #     heading(
# # # # # # # #         current_category.upper(),
# # # # # # # #         "Answer the following question."
# # # # # # # #     )

# # # # # # # #     progress = tk.Label(
# # # # # # # #         root,
# # # # # # # #         text=f"Question {question_index + 1} of {len(questions)}",
# # # # # # # #         font=("Arial", 12, "bold"),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg=BLUE
# # # # # # # #     )
# # # # # # # #     progress.pack(pady=10)

# # # # # # # #     progress_bar = tk.Frame(root, bg="#CBD5E1", height=9)
# # # # # # # #     progress_bar.pack(fill="x", padx=150, pady=5)

# # # # # # # #     progress_fill = tk.Frame(
# # # # # # # #         progress_bar,
# # # # # # # #         bg=BLUE,
# # # # # # # #         height=9,
# # # # # # # #         width=int(600 * (question_index + 1) / len(questions))
# # # # # # # #     )
# # # # # # # #     progress_fill.pack(side="left")

# # # # # # # #     card = tk.Frame(root, bg=WHITE, padx=30, pady=25)
# # # # # # # #     card.pack(fill="x", padx=100, pady=25)

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text=q["question"],
# # # # # # # #         font=("Arial", 16, "bold"),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg=DARK,
# # # # # # # #         wraplength=550
# # # # # # # #     ).pack(pady=15)

# # # # # # # #     for option in q["options"]:
# # # # # # # #         tk.Radiobutton(
# # # # # # # #             card,
# # # # # # # #             text=option,
# # # # # # # #             variable=selected_answer,
# # # # # # # #             value=option,
# # # # # # # #             font=("Arial", 12),
# # # # # # # #             bg=WHITE,
# # # # # # # #             fg=DARK,
# # # # # # # #             activebackground=WHITE,
# # # # # # # #             selectcolor="#DBEAFE",
# # # # # # # #             anchor="w"
# # # # # # # #         ).pack(fill="x", pady=7)

# # # # # # # #     tk.Button(
# # # # # # # #         root,
# # # # # # # #         text="SUBMIT ANSWER",
# # # # # # # #         font=("Arial", 13, "bold"),
# # # # # # # #         bg=BLUE,
# # # # # # # #         fg=WHITE,
# # # # # # # #         relief="flat",
# # # # # # # #         cursor="hand2",
# # # # # # # #         padx=25,
# # # # # # # #         pady=10,
# # # # # # # #         command=check_answer
# # # # # # # #     ).pack(pady=10)

# # # # # # # #     tk.Button(
# # # # # # # #         root,
# # # # # # # #         text="Back to Categories",
# # # # # # # #         font=("Arial", 10),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg=BLUE,
# # # # # # # #         relief="flat",
# # # # # # # #         command=category_screen
# # # # # # # #     ).pack(pady=5)


# # # # # # # # # ---------------- CHECK ANSWER ----------------

# # # # # # # # def check_answer():
# # # # # # # #     global question_index, score

# # # # # # # #     answer = selected_answer.get()

# # # # # # # #     if answer == "":
# # # # # # # #         messagebox.showwarning(
# # # # # # # #             "Select Answer",
# # # # # # # #             "Please select an answer first."
# # # # # # # #         )
# # # # # # # #         return

# # # # # # # #     correct = questions[question_index]["answer"]

# # # # # # # #     if answer == correct:
# # # # # # # #         score += 1
# # # # # # # #         messagebox.showinfo("Result", "Correct Answer! Well done.")
# # # # # # # #     else:
# # # # # # # #         messagebox.showinfo(
# # # # # # # #             "Result",
# # # # # # # #             "Correct answer: " + correct
# # # # # # # #         )

# # # # # # # #     question_index += 1

# # # # # # # #     if question_index < len(questions):
# # # # # # # #         show_question()
# # # # # # # #     else:
# # # # # # # #         result_screen()


# # # # # # # # # ---------------- RESULT SCREEN ----------------

# # # # # # # # def result_screen():
# # # # # # # #     clear_screen()

# # # # # # # #     heading(
# # # # # # # #         "Quiz Completed!",
# # # # # # # #         "Here is your final result."
# # # # # # # #     )

# # # # # # # #     card = tk.Frame(root, bg=WHITE, padx=40, pady=35)
# # # # # # # #     card.pack(padx=150, pady=25, fill="x")

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text="YOUR SCORE",
# # # # # # # #         font=("Arial", 15, "bold"),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg="#64748B"
# # # # # # # #     ).pack(pady=10)

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text=f"{score} / {len(questions)}",
# # # # # # # #         font=("Arial", 42, "bold"),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg=GREEN
# # # # # # # #     ).pack(pady=10)

# # # # # # # #     percentage = int((score / len(questions)) * 100)

# # # # # # # #     tk.Label(
# # # # # # # #         card,
# # # # # # # #         text=f"Score: {percentage}%",
# # # # # # # #         font=("Arial", 15),
# # # # # # # #         bg=WHITE,
# # # # # # # #         fg=DARK
# # # # # # # #     ).pack(pady=10)

# # # # # # # #     tk.Button(
# # # # # # # #         card,
# # # # # # # #         text="PLAY AGAIN",
# # # # # # # #         font=("Arial", 12, "bold"),
# # # # # # # #         bg=BLUE,
# # # # # # # #         fg=WHITE,
# # # # # # # #         relief="flat",
# # # # # # # #         padx=25,
# # # # # # # #         pady=10,
# # # # # # # #         command=category_screen
# # # # # # # #     ).pack(pady=15)

# # # # # # # #     tk.Button(
# # # # # # # #         root,
# # # # # # # #         text="HOME",
# # # # # # # #         font=("Arial", 11),
# # # # # # # #         bg=LIGHT,
# # # # # # # #         fg=BLUE,
# # # # # # # #         relief="flat",
# # # # # # # #         command=home_screen
# # # # # # # #     ).pack(pady=10)


# # # # # # # # # ---------------- RUN APPLICATION ----------------

# # # # # # # # home_screen()
# # # # # # # # root.mainloop()

# # # # # # # import tkinter as tk
# # # # # # # from tkinter import messagebox


# # # # # # # root = tk.Tk()
# # # # # # # root.title("Health Quiz Game")
# # # # # # # root.geometry("900x650")
# # # # # # # root.minsize(750, 550)
# # # # # # # root.configure(bg="#F0F5FF")

# # # # # # # BLUE = "#2563EB"
# # # # # # # DARK = "#172554"
# # # # # # # LIGHT = "#F0F5FF"
# # # # # # # WHITE = "#FFFFFF"

# # # # # # # player_name = ""


# # # # # # # def clear_screen():
# # # # # # #     for widget in root.winfo_children():
# # # # # # #         widget.destroy()


# # # # # # # def create_header():
# # # # # # #     header = tk.Frame(root, bg=BLUE, height=65)
# # # # # # #     header.pack(fill="x")

# # # # # # #     tk.Label(
# # # # # # #         header,
# # # # # # #         text="HEALTH QUIZ GAME",
# # # # # # #         font=("Arial", 19, "bold"),
# # # # # # #         bg=BLUE,
# # # # # # #         fg=WHITE
# # # # # # #     ).pack(pady=17)


# # # # # # # def home_screen():
# # # # # # #     clear_screen()
# # # # # # #     create_header()

# # # # # # #     tk.Label(
# # # # # # #         root,
# # # # # # #         text=f"Welcome, {player_name}",
# # # # # # #         font=("Arial", 25, "bold"),
# # # # # # #         bg=LIGHT,
# # # # # # #         fg=DARK
# # # # # # #     ).pack(pady=40)

# # # # # # #     tk.Button(
# # # # # # #         root,
# # # # # # #         text="Save &continue",
# # # # # # #         font=("Arial", 14, "bold"),
# # # # # # #         bg=BLUE,
# # # # # # #         fg=WHITE,
# # # # # # #         relief="flat",
# # # # # # #         pady=10,
# # # # # # #         padx=12,
# # # # # # #         command=player_screen
# # # # # # #     ).pack(pady=20)

# # # # # # # def player_screen():
# # # # # # #     clear_screen()
# # # # # # #     create_header()
    
# # # # # # #     tk.Label(   
# # # # # # #         root,
# # # # # # #         text="ENTER PLAYERS NAME",
# # # # # # #         font=("Arial", 25, "bold"),
# # # # # # #         bg=LIGHT,
# # # # # # #         fg=DARK
# # # # # # #     ).pack(pady=40)

# # # # # # #     name_entry = tk.Entry(
# # # # # # #         root,
# # # # # # #         font=("Arial", 17),
# # # # # # #         justify="center",
# # # # # # #         bg=BLUE,
# # # # # # #         fg=WHITE,
# # # # # # #         relief="flat",
# # # # # # #         width=25
# # # # # # #     )
# # # # # # #     name_entry.pack(pady=15)

# # # # # # #     def start_game():
# # # # # # #         global player_name

# # # # # # #         name = name_entry.get().strip()

# # # # # # #         if name == "":
# # # # # # #             messagebox.showwarning(
# # # # # # #                 "Invalid Name",
# # # # # # #                 "Please enter a valid name to continue."
# # # # # # #             )
# # # # # # #             return

# # # # # # #         player_name = name
# # # # # # #         home_screen()

# # # # # # #     tk.Button(
# # # # # # #         root,   
# # # # # # #         text="SAVE&CONTINUE",
# # # # # # #         font=("Arial", 14, "bold"),
# # # # # # #         bg=BLUE,
# # # # # # #         fg=WHITE,
# # # # # # #         relief="flat",
# # # # # # #         pady=25,
# # # # # # #         padx=12,
# # # # # # #         command=start_game
# # # # # # #     ).pack(pady=20)


# # # # # # # player_screen()
# # # # # # # root.mainloop()


# # # # # # import tkinter as tk
# # # # # # from tkinter import messagebox


# # # # # # root = tk.Tk()
# # # # # # root.title("Health Quiz Game")
# # # # # # root.geometry("900x650")
# # # # # # root.minsize(750, 550)
# # # # # # root.configure(bg="#F0F5FF")

# # # # # # BLUE = "#2563EB"
# # # # # # DARK = "#172554"
# # # # # # LIGHT = "#F0F5FF"
# # # # # # WHITE = "#FFFFFF"
# # # # # # player_name = ""


# # # # # # def clear_screen():
# # # # # #     for widget in root.winfo_children():
# # # # # #         widget.destroy()


# # # # # # def create_header():
# # # # # #     header = tk.Frame(root, bg=BLUE, height=65)
# # # # # #     header.pack(fill="x")

# # # # # #     tk.Label(
# # # # # #         header,
# # # # # #         text="HEALTH QUIZ GAME",
# # # # # #         font=("Arial", 19, "bold"),
# # # # # #         bg=BLUE,
# # # # # #         fg=WHITE
# # # # # #     ).pack(pady=17)


# # # # # # def start_quiz():
# # # # # #     messagebox.showinfo(
# # # # # #         "Health Quiz",
# # # # # #         f"Quiz starting for {player_name}!"


# # # # # import tkinter as tk
# # # # # from tkinter import messagebox

# # # # # # ========== PINK THEME COLORS ==========


# # # # # # ========== MAIN WINDOW ==========

# # # # # root = tk.Tk()
# # # # # root.title("Health Quiz Game")
# # # # # root.geometry("900x650")
# # # # # root.minsize(750, 550)
# # # # # root.configure(bg=BG)

# # # # # player_name = ""
# # # # # current_category = ""
# # # # # questions = []
# # # # # question_index = 0
# # # # # score = 0
# # # # # selected_answer = tk.StringVar()

# # # # # # ========== QUIZ DATA ==========

# # # # # quiz_data = {
# # # # #     "Nutrition": [
# # # # #         {
# # # # #             "question": "Which food gives us energy?",
# # # # #             "options": ["Rice", "Water", "Salt", "Apple"],
# # # # #             "answer": "Rice"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which vitamin is found in oranges?",
# # # # #             "options": ["Vitamin A", "Vitamin C", "Vitamin D", "Vitamin K"],
# # # # #             "answer": "Vitamin C"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which is a healthy food?",
# # # # #             "options": ["Fruits", "Chips", "Candy", "Soda"],
# # # # #             "answer": "Fruits"
# # # # #         }
# # # # #     ],

# # # # #     "Fitness": [
# # # # #         {
# # # # #             "question": "Which activity improves fitness?",
# # # # #             "options": ["Walking", "Sleeping", "Watching TV", "Sitting"],
# # # # #             "answer": "Walking"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which activity improves flexibility?",
# # # # #             "options": ["Yoga", "Gaming", "Sleeping", "Sitting"],
# # # # #             "answer": "Yoga"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which is a physical activity?",
# # # # #             "options": ["Cycling", "Watching TV", "Reading", "Sleeping"],
# # # # #             "answer": "Cycling"
# # # # #         }
# # # # #     ],

# # # # #     "Mental Health": [
# # # # #         {
# # # # #             "question": "Which activity helps manage stress?",
# # # # #             "options": ["Meditation", "Overworking", "Worrying", "Skipping sleep"],
# # # # #             "answer": "Meditation"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which habit supports mental well-being?",
# # # # #             "options": ["Good sleep", "No breaks", "Overworking", "Isolation"],
# # # # #             "answer": "Good sleep"
# # # # #         },
# # # # #         {
# # # # #             "question": "What can improve your mood?",
# # # # #             "options": ["Talking to someone", "Staying worried", "Skipping rest", "Ignoring feelings"],
# # # # #             "answer": "Talking to someone"
# # # # #         }
# # # # #     ],

# # # # #     "Disease Prevention": [
# # # # #         {
# # # # #             "question": "What helps prevent the spread of germs?",
# # # # #             "options": ["Handwashing", "Dirty hands", "Sharing towels", "Nothing"],
# # # # #             "answer": "Handwashing"
# # # # #         },
# # # # #         {
# # # # #             "question": "What should we do before eating?",
# # # # #             "options": ["Wash hands", "Skip cleaning", "Touch dirty objects", "Nothing"],
# # # # #             "answer": "Wash hands"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which habit helps prevent illness?",
# # # # #             "options": ["Good hygiene", "Poor hygiene", "Skipping meals", "No sleep"],
# # # # #             "answer": "Good hygiene"
# # # # #         }
# # # # #     ]
# # # # # }

# # # # # import tkinter as tk
# # # # # from tkinter import messagebox

# # # # # root = tk.Tk()
# # # # # root.title("Health Quiz Game")
# # # # # root.geometry("900x650")
# # # # # root.configure(bg="white")

# # # # # PINK = "#EC4899"
# # # # # DARK_PINK = "#BE185D"
# # # # # BG = "#FDF2F8"
# # # # # PANEL = "#FFFFFF"
# # # # # TEXT = "#333333"
# # # # # LIGHT_PINK = "#FBCFE8"
# # # # # LIGHT_BLUE = "#DBEAFE"
# # # # # BLUE = "#2563EB"

# # # # # player_name = ""
# # # # # current_category = ""
# # # # # questions = []
# # # # # question_index = 0
# # # # # score = 0

# # # # # selected_answer = tk.StringVar()

# # # # # def clear_screen():
# # # # #     for widget in root.winfo_children():
# # # # #         widget.destroy()


# # # # # def create_header():
# # # # #     header = tk.Frame(root, bg=PINK, height=70)
# # # # #     header.pack(fill="x")

# # # # #     tk.Label(
# # # # #         header,
# # # # #         text="♥ HEALTH QUIZ GAME ♥",
# # # # #         font=("Arial", 21, "bold"),
# # # # #         bg=PINK,
# # # # #         fg="white"
# # # # #     ).pack(pady=18)


# # # # # def create_button(parent, text, command):
# # # # #     return tk.Button(
# # # # #         parent,
# # # # #         text=text,
# # # # #         font=("Arial", 13, "bold"),
# # # # #         bg=PINK,
# # # # #         fg="white",
# # # # #         activebackground=DARK_PINK,
# # # # #         activeforeground="white",
# # # # #         relief="flat",
# # # # #         cursor="hand2",
# # # # #         padx=25,
# # # # #         pady=12,
# # # # #         command=command
# # # # #     )


# # # # # # ========== PLAYER NAME PAGE ==========

# # # # # def player_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="WELCOME PLAYER!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_PINK
# # # # #     ).pack(pady=40)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="Enter Your Name",
# # # # #         font=("Arial", 17, "bold"),
# # # # #         bg=BG,
# # # # #         fg=TEXT
# # # # #     ).pack(pady=10)

# # # # #     name_entry = tk.Entry(
# # # # #         root,
# # # # #         font=("Arial", 17),
# # # # #         justify="center",
# # # # #         bg=PANEL,
# # # # #         fg=TEXT,
# # # # #         insertbackground=TEXT,
# # # # #         relief="solid",
# # # # #         width=25
# # # # #     )
# # # # #     name_entry.pack(pady=15)
# # # # #     name_entry.focus()

# # # # #     def save_name():
# # # # #         global player_name

# # # # #         name = name_entry.get().strip()

# # # # #         if name == "":
# # # # #             messagebox.showwarning(
# # # # #                 "Warning",
# # # # #                 "Please enter your name!"
# # # # #             )
# # # # #             return

# # # # #         player_name = name
# # # # #         home_screen()

# # # # #     create_button(
# # # # #         root,
# # # # #         "SAVE & CONTINUE",
# # # # #         save_name
# # # # #     ).pack(pady=20)

# # # # #     name_entry.bind(
# # # # #         "<Return>",
# # # # #         lambda event: save_name()
# # # # #     )


# # # # # # ========== HOME PAGE ==========

# # # # # def home_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Welcome, {player_name}!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_PINK
# # # # #     ).pack(pady=45)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="YOUR HEALTH, YOUR KNOWLEDGE!",
# # # # #         font=("Arial", 18, "bold"),
# # # # #         bg=BG,
# # # # #         fg=TEXT
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="Learn Health • Play Quiz • Get Score",
# # # # #         font=("Arial", 14),
# # # # #         bg=BG,
# # # # #         fg=DARK_PINK
# # # # #     ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "START QUIZ",
# # # # #         category_screen
# # # # #     ).pack(pady=30)

# # # # #     create_button(
# # # # #         root,
# # # # #         "CHANGE NAME",
# # # # #         player_screen
# # # # #     ).pack(pady=5)


# # # # # # ========== CATEGORY PAGE ==========

# # # # # def category_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="CHOOSE YOUR CATEGORY",
# # # # #         font=("Arial", 24, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_PINK
# # # # #     ).pack(pady=30)

# # # # #     for category in quiz_data:
# # # # #         create_button(
# # # # #             root,
# # # # #             category,
# # # # #             lambda c=category: start_quiz(c)
# # # # #         ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "BACK TO HOME",
# # # # #         home_screen
# # # # #     ).pack(pady=15)


# # # # # # ========== START QUIZ ==========

# # # # # def start_quiz(category):
# # # # #     global current_category
# # # # #     global questions, question_index, score

# # # # #     current_category = category
# # # # #     questions = quiz_data[category]
# # # # #     question_index = 0
# # # # #     score = 0

# # # # #     show_question()



# # # # # questions = [
# # # # #     {
# # # # #         "question": "1. Which vitamin do we get from sunlight?",
# # # # #         "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# # # # #         "answer": 3
# # # # #     },
# # # # #     {
# # # # #         "question": "2. How many glasses of water are commonly recommended daily?",
# # # # #         "options": ["1-2", "3-4", "8-10", "15-20"],
# # # # #         "answer": 2
# # # # #     },
# # # # #     {
# # # # #         "question": "3. Which food is rich in protein?",
# # # # #         "options": ["Eggs", "Candy", "Cold drink", "Chips"],
# # # # #         "answer": 0
# # # # #     },
# # # # #     {
# # # # #         "question": "4. Which activity helps reduce stress?",
# # # # #         "options": ["Meditation", "Skipping sleep", "Junk food", "No exercise"],
# # # # #         "answer": 0
# # # # #     },
# # # # #     {
# # # # #         "question": "5. Which habit is good for health?",
# # # # #         "options": ["Regular exercise", "Smoking", "Skipping meals", "Less sleep"],
# # # # #         "answer": 0
# # # # #     }
# # # # # ]

# # # # # current_question = 0
# # # # # score = 0
# # # # # answer_var = None


# # # # # def start_quiz():
# # # # #     global current_question, score
# # # # #     current_question = 0
# # # # #     score = 0
# # # # #     show_question()


# # # # # def show_question():
# # # # #     global answer_var

# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     if current_question >= len(questions):
# # # # #         result_screen()
# # # # #         return

# # # # #     q = questions[current_question]

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Player: {player_name}",
# # # # #         font=("Arial", 15, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Question {current_question + 1} / {len(questions)}",
# # # # #         font=("Arial", 18, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=10)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=q["question"],
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK,
# # # # #         wraplength=750
# # # # #     ).pack(pady=25)

# # # # #     answer_var = tk.IntVar(value=-1)

# # # # #     for i, option in enumerate(q["options"]):
# # # # #         tk.Radiobutton(
# # # # #             root,
# # # # #             text=option,
# # # # #             variable=answer_var,
# # # # #             value=i,
# # # # #             font=("Arial", 15),
# # # # #             bg=LIGHT,
# # # # #             fg=DARK,
# # # # #             selectcolor=WHITE
# # # # #         ).pack(anchor="w", padx=250, pady=8)

# # # # #     tk.Button(
# # # # #         root,
# # # # #         text="NEXT QUESTION",
# # # # #         font=("Arial", 14, "bold"),
# # # # #         bg=BLUE,
# # # # #         fg=WHITE,
# # # # #         command=next_question,
# # # # #         padx=20,
# # # # #         pady=10
# # # # #     ).pack(pady=30)


# # # # # def next_question():
# # # # #     global current_question, score

# # # # #     selected = answer_var.get()

# # # # #     if selected == -1:
# # # # #         messagebox.showwarning(
# # # # #             "Select Answer",
# # # # #             "Please select an answer!"
# # # # #         )
# # # # #         return

# # # # #     if selected == questions[current_question]["answer"]:
# # # # #         score += 1

# # # # #     current_question += 1
# # # # #     show_question()


# # # # # def result_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="QUIZ COMPLETED!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=40)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Congratulations, {player_name}!",
# # # # #         font=("Arial", 20, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Your Score: {score} / {len(questions)}",
# # # # #         font=("Arial", 23, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK
# # # # #     ).pack(pady=20)

# # # # #     tk.Button(
# # # # #         root,
# # # # #         text="PLAY AGAIN",
# # # # #         font=("Arial", 14, "bold"),
# # # # #         bg=BLUE,
# # # # #         fg=WHITE,
# # # # #         command=start_quiz
# # # # #     ).pack(pady=15)

# # # # #     tk.Button(
# # # # #         root,
# # # # #         text="HOME",
# # # # #         font=("Arial", 14, "bold"),
# # # # #         bg=BLUE,
# # # # #         fg=WHITE,
# # # # #         command=home_screen
# # # # #     ).pack(pady=10)


# # # # # def show_question():
# # # # #     clear_screen()
# # # # #     selected_answer.set("")

# # # # #     create_header()

# # # # #     q = questions[question_index]

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=current_category.upper(),
# # # # #         font=("Arial", 22, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_PINK
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Question {question_index + 1} / {len(questions)}",
# # # # #         font=("Arial", 14, "bold"),
# # # # #         bg=BG,
# # # # #         fg=TEXT
# # # # #     ).pack(pady=10)

# # # # #     card = tk.Frame(
# # # # #         root,
# # # # #         bg=PANEL,
# # # # #         padx=30,
# # # # #         pady=20,
# # # # #         highlightbackground=LIGHT_PINK,
# # # # #         highlightthickness=2
# # # # #     )
# # # # #     card.pack(fill="x", padx=90, pady=15)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=q["question"],
# # # # #         font=("Arial", 17, "bold"),
# # # # #         bg=PANEL,
# # # # #         fg=TEXT,
# # # # #         wraplength=600
# # # # #     ).pack(pady=15)

# # # # #     for option in q["options"]:
# # # # #         tk.Radiobutton(
# # # # #             card,
# # # # #             text=option,
# # # # #             variable=selected_answer,
# # # # #             value=option,
# # # # #             font=("Arial", 13),
# # # # #             bg=PANEL,
# # # # #             fg=TEXT,
# # # # #             activebackground=PANEL,
# # # # #             selectcolor=LIGHT_BLUE
# # # # #         ).pack(anchor="w", pady=6)

# # # # #     create_button(
# # # # #         root,
# # # # #         "SUBMIT ANSWER",
# # # # #         check_answer
# # # # #     ).pack(pady=15)


# # # # # # ========== CHECK ANSWER ==========

# # # # # def check_answer():
# # # # #     global question_index, score

# # # # #     answer = selected_answer.get()

# # # # #     if answer == "":
# # # # #         messagebox.showwarning(
# # # # #             "Warning",
# # # # #             "Please select an answer!"
# # # # #         )
# # # # #         return

# # # # #     correct = questions[question_index]["answer"]

# # # # #     if answer == correct:
# # # # #         score += 1
# # # # #         messagebox.showinfo(
# # # # #             "Correct",
# # # # #             "Excellent! Correct Answer!"
# # # # #         )
# # # # #     else:
# # # # #         messagebox.showinfo(
# # # # #             "Wrong Answer",
# # # # #             "Correct answer: " + correct
# # # # #         )

# # # # #     question_index += 1

# # # # #     if question_index < len(questions):
# # # # #         show_question()
# # # # #     else:
# # # # #         result_screen()


# # # # # # ========== RESULT PAGE ==========

# # # # # def result_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     percentage = int((score / len(questions)) * 100)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="QUIZ COMPLETED!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=BG,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=35)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Congratulations, {player_name}!",
# # # # #         font=("Arial", 18, "bold"),
# # # # #         bg=BG,
# # # # #         fg=TEXT
# # # # #     ).pack(pady=10)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"{score} / {len(questions)}",
# # # # #         font=("Arial", 42, "bold"),
# # # # #         bg=BG,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Your Score: {percentage}%",
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=BG,
# # # # #         fg= BLUE
# # # # #     ).pack(pady=10)

# # # # #     if percentage >= 70:
# # # # #         result_message = "Great Job! Keep Learning!"
# # # # #     elif percentage >= 40:
# # # # #         result_message = "Good Try! Practice More!"
# # # # #     else:
# # # # #         result_message = "Keep Practicing!"

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=result_message,
# # # # #         font=("Arial", 16, "bold"),
# # # # #         bg=BG,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "PLAY AGAIN",
# # # # #         category_screen
# # # # #     ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "HOME",
# # # # #         home_screen
# # # # #     ).pack(pady=5)


# # # # # # ========== RUN APPLICATION ==========

# # # # # player_screen()
# # # # # root.mainloop()


# # # # # questions = [
# # # # #     {
# # # # #         "question": "1. Which vitamin do we get from sunlight?",
# # # # #         "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# # # # #         "answer": 3
# # # # #     },
# # # # #     {
# # # # #         "question": "2. How many glasses of water are commonly recommended daily?",
# # # # #         "options": ["1-2", "3-4", "8-10", "15-20"],
# # # # #         "answer": 2
# # # # #     },
# # # # #     {
# # # # #         "question": "3. Which food is rich in protein?",
# # # # #         "options": ["Eggs", "Candy", "Cold drink", "Chips"],
# # # # #         "answer": 0
# # # # #     },
# # # # #     {
# # # # #         "question": "4. Which activity helps reduce stress?",
# # # # #         "options": ["Meditation", "Skipping sleep", "Junk food", "No exercise"],
# # # # #         "answer": 0
# # # # #     },
# # # # #     {
# # # # #         "question": "5. Which habit is good for health?",
# # # # #         "options": ["Regular exercise", "Smoking", "Skipping meals", "Less sleep"],
# # # # #         "answer": 0
# # # # #     }
# # # # # ]

# # # # # current_question = 0
# # # # # score = 0
# # # # # answer_var = None

# # # # # def start_quiz():
# # # # #     global current_question, score
# # # # #     current_question = 0
# # # # #     score = 0
# # # # #     show_question()


# # # # # def show_question():
# # # # #     global answer_var

# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     if current_question >= len(questions):
# # # # #         result_screen()
# # # # #         return

# # # # #     q = questions[current_question]

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Player: {player_name}",
# # # # #         font=("Arial", 15, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Question {current_question + 1} / {len(questions)}",
# # # # #         font=("Arial", 18, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=10)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=q["question"],
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=LIGHT,
# # # # #         fg=DARK,
# # # # #         wraplength=750
# # # # #     ).pack(pady=25)

# # # # #     answer_var = tk.IntVar(value=-1)

# # # # #     for i, option in enumerate(q["options"]):
# # # # #         tk.Radiobutton(
# # # # #             root,
# # # # #             text=option,
# # # # #             variable=answer_var,
# # # # #             value=i,
# # # # #             font=("Arial", 15),
# # # # #             bg=LIGHT,
# # # # #             fg=DARK,
# # # # #             selectcolor=WHITE
# # # # #         ).pack(anchor="w", padx=250, pady=8)

# # # # #     tk.Button(
# # # # #         root,
# # # # #         text="NEXT QUESTION",
# # # # #         font=("Arial", 14, "bold"),
# # # # #         bg=BLUE,
# # # # #         fg=WHITE,
# # # # #         command=next_question,
# # # # #         padx=20,
# # # # #         pady=10
# # # # #     ).pack(pady=30)


# # # # # import tkinter as tk
# # # # # from tkinter import messagebox
# # # # # from tkinter import ttk

# # # # # # ================= MAIN WINDOW =================

# # # # # root = tk.Tk()
# # # # # root.title("Health Quiz Game")
# # # # # root.geometry("900x650")
# # # # # root.minsize(750, 600)
# # # # # root.configure(bg="#FFF7ED")

# # # # # # ================= COLORS =================

# # # # # BG = "#EFF8FF"
# # # # # WHITE = "#FFFFFF"
# # # # # BLUE = "#38BDF8"
# # # # # DARK_BLUE = "#0369A1"
# # # # # NAVY = "#0F172A"
# # # # # LIGHT_BLUE = "#DBEAFE"
# # # # # GREEN = "#16A34A"
# # # # # RED = "#DC2626"
# # # # # GRAY = "#64748B"

# # # # # # ================= VARIABLES =================

# # # # # player_name = ""
# # # # # current_category = ""
# # # # # questions = []
# # # # # question_index = 0
# # # # # score = 0

# # # # # selected_answer = tk.StringVar()

# # # # # # ================= QUIZ DATA =================

# # # # # quiz_data = {
# # # # #     "Nutrition": [
# # # # #         {
# # # # #             "question": "Which vitamin do we get from sunlight?",
# # # # #             "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# # # # #             "answer": "Vitamin D"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which food is rich in protein?",
# # # # #             "options": ["Eggs", "Candy", "Cold Drink", "Chips"],
# # # # #             "answer": "Eggs"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which nutrient gives energy?",
# # # # #             "options": ["Carbohydrates", "Water", "Vitamins", "Minerals"],
# # # # #             "answer": "Carbohydrates"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which fruit is rich in Vitamin C?",
# # # # #             "options": ["Orange", "Banana", "Apple", "Grapes"],
# # # # #             "answer": "Orange"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which is a healthy food choice?",
# # # # #             "options": ["Fresh Fruits", "Junk Food", "Candy", "Chips"],
# # # # #             "answer": "Fresh Fruits"
# # # # #         }
# # # # #     ],

# # # # #     "Fitness": [
# # # # #         {
# # # # #             "question": "Which activity improves physical fitness?",
# # # # #             "options": ["Walking", "Sleeping all day", "Watching TV", "Sitting"],
# # # # #             "answer": "Walking"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which exercise improves flexibility?",
# # # # #             "options": ["Yoga", "Sleeping", "Gaming", "Watching TV"],
# # # # #             "answer": "Yoga"
# # # # #         },
# # # # #         {
# # # # #             "question": "What should we do before exercise?",
# # # # #             "options": ["Warm-up", "Eat junk food", "Skip water", "Sleep"],
# # # # #             "answer": "Warm-up"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which activity strengthens muscles?",
# # # # #             "options": ["Strength Training", "Watching TV", "Sitting", "Sleeping"],
# # # # #             "answer": "Strength Training"
# # # # #         },
# # # # #         {
# # # # #             "question": "Why is regular physical activity important?",
# # # # #             "options": [
# # # # #                 "Supports Health",
# # # # #                 "Reduces Energy",
# # # # #                 "Causes Laziness",
# # # # #                 "Stops Movement"
# # # # #             ],
# # # # #             "answer": "Supports Health"
# # # # #         }
# # # # #     ],

# # # # #     "Mental Health": [
# # # # #         {
# # # # #             "question": "Which activity can help reduce stress?",
# # # # #             "options": ["Meditation", "Skipping Sleep", "Overthinking", "Isolation"],
# # # # #             "answer": "Meditation"
# # # # #         },
# # # # #         {
# # # # #             "question": "How can we support mental health?",
# # # # #             "options": ["Talk to Someone", "Ignore Everyone", "Skip Meals", "Avoid Rest"],
# # # # #             "answer": "Talk to Someone"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which habit supports good sleep?",
# # # # #             "options": [
# # # # #                 "Regular Sleep Schedule",
# # # # #                 "Late Night Gaming",
# # # # #                 "Too Much Caffeine",
# # # # #                 "No Sleep Routine"
# # # # #             ],
# # # # #             "answer": "Regular Sleep Schedule"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which activity helps relax the mind?",
# # # # #             "options": ["Deep Breathing", "Excessive Stress", "Skipping Rest", "Overworking"],
# # # # #             "answer": "Deep Breathing"
# # # # #         },
# # # # #         {
# # # # #             "question": "What is important for emotional well-being?",
# # # # #             "options": [
# # # # #                 "Healthy Relationships",
# # # # #                 "Constant Worry",
# # # # #                 "Ignoring Feelings",
# # # # #                 "No Rest"
# # # # #             ],
# # # # #             "answer": "Healthy Relationships"
# # # # #         }
# # # # #     ],

# # # # #     "Disease Prevention": [
# # # # #         {
# # # # #             "question": "When should we wash our hands?",
# # # # #             "options": [
# # # # #                 "Before Eating",
# # # # #                 "Never",
# # # # #                 "Once a Month",
# # # # #                 "Only at Night"
# # # # #             ],
# # # # #             "answer": "Before Eating"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which habit helps prevent infections?",
# # # # #             "options": [
# # # # #                 "Personal Hygiene",
# # # # #                 "Dirty Hands",
# # # # #                 "Sharing Towels",
# # # # #                 "Ignoring Hygiene"
# # # # #             ],
# # # # #             "answer": "Personal Hygiene"
# # # # #         },
# # # # #         {
# # # # #             "question": "What helps protect us from certain diseases?",
# # # # #             "options": ["Vaccination", "Skipping Meals", "Less Sleep", "Junk Food"],
# # # # #             "answer": "Vaccination"
# # # # #         },
# # # # #         {
# # # # #             "question": "Which is a safe drinking water practice?",
# # # # #             "options": [
# # # # #                 "Drink Clean Water",
# # # # #                 "Drink Dirty Water",
# # # # #                 "Use Open Containers",
# # # # #                 "Ignore Water Quality"
# # # # #             ],
# # # # #             "answer": "Drink Clean Water"
# # # # #         },
# # # # #         {
# # # # #             "question": "What should we do when coughing?",
# # # # #             "options": [
# # # # #                 "Cover Mouth",
# # # # #                 "Cough Openly",
# # # # #                 "Touch Everyone",
# # # # #                 "Ignore Hygiene"
# # # # #             ],
# # # # #             "answer": "Cover Mouth"
# # # # #         }
# # # # #     ]
# # # # # }


# # # # # # ================= COMMON FUNCTIONS =================

# # # # # def clear_screen():
# # # # #     for widget in root.winfo_children():
# # # # #         widget.destroy()


# # # # # def create_header():
# # # # #     header = tk.Frame(root, bg=DARK_BLUE, height=75)
# # # # #     header.pack(fill="x")
# # # # #     header.pack_propagate(False)

# # # # #     tk.Label(
# # # # #         header,
# # # # #         text="✚ HEALTH QUIZ GAME",
# # # # #         font=("Arial", 23, "bold"),
# # # # #         bg=DARK_BLUE,
# # # # #         fg=WHITE
# # # # #     ).pack(pady=18)


# # # # # def create_button(parent, text, command):
# # # # #     return tk.Button(
# # # # #         parent,
# # # # #         text=text,
# # # # #         font=("Arial", 12, "bold"),
# # # # #         bg=BLUE,
# # # # #         fg=NAVY,
# # # # #         activebackground=DARK_BLUE,
# # # # #         activeforeground=WHITE,
# # # # #         relief="flat",
# # # # #         cursor="hand2",
# # # # #         padx=25,
# # # # #         pady=12,
# # # # #         command=command
# # # # #     )


# # # # # def create_card(parent):
# # # # #     card = tk.Frame(
# # # # #         parent,
# # # # #         bg=WHITE,
# # # # #         padx=25,
# # # # #         pady=20,
# # # # #         highlightbackground=LIGHT_BLUE,
# # # # #         highlightthickness=2
# # # # #     )
# # # # #     return card


# # # # # # ================= PLAYER NAME PAGE =================

# # # # # def player_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     card = create_card(root)
# # # # #     card.pack(pady=75, padx=100)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text="WELCOME PLAYER!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=20)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text="Enter Your Name",
# # # # #         font=("Arial", 16, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=NAVY
# # # # #     ).pack(pady=10)

# # # # #     name_entry = tk.Entry(
# # # # #         card,
# # # # #         font=("Arial", 16),
# # # # #         justify="center",
# # # # #         width=25,
# # # # #         relief="solid",
# # # # #         bd=1
# # # # #     )
# # # # #     name_entry.pack(pady=15)
# # # # #     name_entry.focus()

# # # # #     def save_name():
# # # # #         global player_name

# # # # #         name = name_entry.get().strip()

# # # # #         if not name:
# # # # #             messagebox.showwarning(
# # # # #                 "Warning",
# # # # #                 "Please enter your name!"
# # # # #             )
# # # # #             return

# # # # #         player_name = name
# # # # #         home_screen()

# # # # #     create_button(
# # # # #         card,
# # # # #         "SAVE & CONTINUE",
# # # # #         save_name
# # # # #     ).pack(pady=20)

# # # # #     name_entry.bind(
# # # # #         "<Return>",
# # # # #         lambda event: save_name()
# # # # #     )


# # # # # # ================= HOME PAGE =================

# # # # # def home_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Welcome, {player_name}!",
# # # # #         font=("Arial", 28, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=40)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="YOUR HEALTH, YOUR KNOWLEDGE!",
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=BG,
# # # # #         fg=NAVY
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="Learn Health  •  Play Quiz  •  Get Score",
# # # # #         font=("Arial", 14),
# # # # #         bg=BG,
# # # # #         fg=GRAY
# # # # #     ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "▶ START QUIZ",
# # # # #         category_screen
# # # # #     ).pack(pady=30)

# # # # #     create_button(
# # # # #         root,
# # # # #         "CHANGE NAME",
# # # # #         player_screen
# # # # #     ).pack(pady=5)


# # # # # # ================= CATEGORY PAGE =================

# # # # # def category_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="CHOOSE YOUR CATEGORY",
# # # # #         font=("Arial", 24, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=25)

# # # # #     categories = [
# # # # #         ("🥗  NUTRITION", "Nutrition"),
# # # # #         ("🏃  FITNESS", "Fitness"),
# # # # #         ("🧠  MENTAL HEALTH", "Mental Health"),
# # # # #         ("🛡  DISEASE PREVENTION", "Disease Prevention")
# # # # #     ]

# # # # #     for display_name, category in categories:
# # # # #         create_button(
# # # # #             root,
# # # # #             display_name,
# # # # #             lambda c=category: start_quiz(c)
# # # # #         ).pack(pady=9)

# # # # #     create_button(
# # # # #         root,
# # # # #         "← BACK TO HOME",
# # # # #         home_screen
# # # # #     ).pack(pady=20)


# # # # # # ================= START QUIZ =================

# # # # # def start_quiz(category):
# # # # #     global current_category, questions
# # # # #     global question_index, score

# # # # #     current_category = category
# # # # #     questions = quiz_data[category]

# # # # #     question_index = 0
# # # # #     score = 0

# # # # #     show_question()


# # # # # # ================= QUESTION PAGE =================

# # # # # def show_question():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     q = questions[question_index]

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=current_category.upper(),
# # # # #         font=("Arial", 21, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=12)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Player: {player_name}",
# # # # #         font=("Arial", 13, "bold"),
# # # # #         bg=BG,
# # # # #         fg=GRAY
# # # # #     ).pack(pady=5)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text=f"Question {question_index + 1} / {len(questions)}",
# # # # #         font=("Arial", 15, "bold"),
# # # # #         bg=BG,
# # # # #         fg=NAVY
# # # # #     ).pack(pady=8)

# # # # #     # Progress Bar

# # # # #     progress_style = ttk.Style()
# # # # #     progress_style.theme_use("clam")
# # # # #     progress_style.configure(
# # # # #         "Blue.Horizontal.TProgressbar",
# # # # #         troughcolor=LIGHT_BLUE,
# # # # #         background=BLUE,
# # # # #         thickness=12
# # # # #     )

# # # # #     progress = ttk.Progressbar(
# # # # #         root,
# # # # #         style="Blue.Horizontal.TProgressbar",
# # # # #         length=500,
# # # # #         maximum=len(questions),
# # # # #         value=question_index
# # # # #     )
# # # # #     progress.pack(pady=8)

# # # # #     # Question Card

# # # # #     card = create_card(root)
# # # # #     card.pack(fill="x", padx=90, pady=18)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=q["question"],
# # # # #         font=("Arial", 18, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=NAVY,
# # # # #         wraplength=650
# # # # #     ).pack(pady=20)

# # # # #     selected_answer.set("")

# # # # #     for option in q["options"]:
# # # # #         tk.Radiobutton(
# # # # #             card,
# # # # #             text=option,
# # # # #             variable=selected_answer,
# # # # #             value=option,
# # # # #             font=("Arial", 14),
# # # # #             bg=WHITE,
# # # # #             fg=NAVY,
# # # # #             activebackground=WHITE,
# # # # #             selectcolor=LIGHT_BLUE,
# # # # #             cursor="hand2"
# # # # #         ).pack(anchor="w", padx=100, pady=7)

# # # # #     create_button(
# # # # #         root,
# # # # #         "SUBMIT ANSWER →",
# # # # #         check_answer
# # # # #     ).pack(pady=15)


# # # # # # ================= CHECK ANSWER =================

# # # # # def check_answer():
# # # # #     global question_index, score

# # # # #     answer = selected_answer.get()

# # # # #     if answer == "":
# # # # #         messagebox.showwarning(
# # # # #             "Warning",
# # # # #             "Please select an answer!"
# # # # #         )
# # # # #         return

# # # # #     correct_answer = questions[question_index]["answer"]

# # # # #     if answer == correct_answer:
# # # # #         score += 1

# # # # #         messagebox.showinfo(
# # # # #             "Correct Answer",
# # # # #             "Excellent! Your answer is correct!"
# # # # #         )

# # # # #     else:
# # # # #         messagebox.showinfo(
# # # # #             "Wrong Answer",
# # # # #             f"Correct Answer: {correct_answer}"
# # # # #         )

# # # # #     question_index += 1

# # # # #     if question_index < len(questions):
# # # # #         show_question()
# # # # #     else:
# # # # #         result_screen()


# # # # # # ================= RESULT PAGE =================

# # # # # def result_screen():
# # # # #     clear_screen()
# # # # #     create_header()

# # # # #     total = len(questions)
# # # # #     percentage = round((score / total) * 100)

# # # # #     tk.Label(
# # # # #         root,
# # # # #         text="🏆 QUIZ COMPLETED!",
# # # # #         font=("Arial", 27, "bold"),
# # # # #         bg=BG,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=30)

# # # # #     card = create_card(root)
# # # # #     card.pack(padx=100, pady=10)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=f"Congratulations, {player_name}!",
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=NAVY
# # # # #     ).pack(pady=15)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=f"{score} / {total}",
# # # # #         font=("Arial", 43, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=BLUE
# # # # #     ).pack(pady=10)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=f"Your Score: {percentage}%",
# # # # #         font=("Arial", 19, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=DARK_BLUE
# # # # #     ).pack(pady=10)

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=f"Correct Answers: {score}    Wrong Answers: {total - score}",
# # # # #         font=("Arial", 13),
# # # # #         bg=WHITE,
# # # # #         fg=GRAY
# # # # #     ).pack(pady=10)

# # # # #     if percentage >= 80:
# # # # #         result_message = "Excellent! You are a Health Champion!"
# # # # #     elif percentage >= 60:
# # # # #         result_message = "Great Job! Keep Learning!"
# # # # #     elif percentage >= 40:
# # # # #         result_message = "Good Try! Practice More!"
# # # # #     else:
# # # # #         result_message = "Keep Practicing! You Can Do It!"

# # # # #     tk.Label(
# # # # #         card,
# # # # #         text=result_message,
# # # # #         font=("Arial", 15, "bold"),
# # # # #         bg=WHITE,
# # # # #         fg=GREEN if percentage >= 60 else DARK_BLUE
# # # # #     ).pack(pady=15)

# # # # #     create_button(
# # # # #         root,
# # # # #         "↻ PLAY AGAIN",
# # # # #         category_screen
# # # # #     ).pack(pady=10)

# # # # #     create_button(
# # # # #         root,
# # # # #         "⌂ HOME",
# # # # #         home_screen
# # # # #     ).pack(pady=5)


# # # # # # ================= RUN APPLICATION =================

# # # # # player_screen()

# # # # # root.mainloop()



# # # import tkinter as tk
# # # from tkinter import messagebox, ttk

# # # # ---------- COLOUR THEME ----------
# # # BG = "#FFF7ED"
# # # DARK = "#7C2D12"
# # # ORANGE = "#EA580C"
# # # PEACH = "#FDBA74"
# # # WHITE = "#FFFFFF"
# # # TEXT = "#431407"
# # # LIGHT = "#FFEDD5"

# # # # ---------- QUIZ DATA ----------
# # # quiz_data = {
# # #     "Nutrition": [
# # #         {"question": "Which vitamin do we get from sunlight?",
# # #          "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# # #          "answer": "Vitamin D"},

# # #         {"question": "Which food is rich in protein?",
# # #          "options": ["Rice", "Eggs", "Sugar", "Butter"],
# # #          "answer": "Eggs"},

# # #         {"question": "Which mineral is important for bones?",
# # #          "options": ["Iron", "Calcium", "Sodium", "Iodine"],
# # #          "answer": "Calcium"},

# # #         {"question": "Which fruit is rich in Vitamin C?",
# # #          "options": ["Orange", "Banana", "Apple", "Grapes"],
# # #          "answer": "Orange"},

# # #         {"question": "Which is a healthy drink?",
# # #          "options": ["Soft Drink", "Water", "Soda", "Energy Drink"],
# # #          "answer": "Water"},

# # #         {"question": "Which food gives us energy?",
# # #          "options": ["Rice", "Water", "Salt", "Minerals"],
# # #          "answer": "Rice"},

# # #         {"question": "Which vegetable is rich in Vitamin A?",
# # #          "options": ["Carrot", "Potato", "Onion", "Cucumber"],
# # #          "answer": "Carrot"},

# # #         {"question": "Which nutrient helps build muscles?",
# # #          "options": ["Protein", "Sugar", "Salt", "Water"],
# # #          "answer": "Protein"},

# # #         {"question": "Which of these is a whole grain?",
# # #          "options": ["Oats", "Candy", "Chocolate", "Soda"],
# # #          "answer": "Oats"},

# # #         {"question": "Which food is a good source of calcium?",
# # #          "options": ["Milk", "Chips", "Candy", "Cola"],
# # #          "answer": "Milk"}
# # #     ],

# # #     "Fitness": [
# # #         {"question": "Which activity improves fitness?",
# # #          "options": ["Walking", "Sitting", "Watching TV", "Sleeping"],
# # #          "answer": "Walking"},

# # #         {"question": "Which exercise improves flexibility?",
# # #          "options": ["Yoga", "Gaming", "Sleeping", "Reading"],
# # #          "answer": "Yoga"},

# # #         {"question": "How many minutes of moderate exercise are recommended weekly for adults?",
# # #          "options": ["30", "60", "150", "500"],
# # #          "answer": "150"},

# # #         {"question": "Which organ pumps blood?",
# # #          "options": ["Lungs", "Heart", "Brain", "Stomach"],
# # #          "answer": "Heart"},

# # #         {"question": "What should you do before exercise?",
# # #          "options": ["Warm up", "Sleep", "Eat too much", "Nothing"],
# # #          "answer": "Warm up"},

# # #         {"question": "Which activity improves heart health?",
# # #          "options": ["Cycling", "Sitting", "Gaming", "Watching TV"],
# # #          "answer": "Cycling"},

# # #         {"question": "Which exercise helps improve balance?",
# # #          "options": ["Standing on one leg", "Sleeping", "Reading", "Eating"],
# # #          "answer": "Standing on one leg"},

# # #         {"question": "Why is stretching useful?",
# # #          "options": ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
# # #          "answer": "Improves flexibility"},

# # #         {"question": "Which is a good daily habit?",
# # #          "options": ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
# # #          "answer": "Regular movement"},

# # #         {"question": "What should you do after exercise?",
# # #          "options": ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
# # #          "answer": "Cool down"}
# # #     ],

# # #     "Mental Health": [
# # #         {"question": "Which activity can help reduce stress?",
# # #          "options": ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
# # #          "answer": "Meditation"},

# # #         {"question": "Which is important for mental health?",
# # #          "options": ["Good sleep", "No rest", "Isolation", "Excessive stress"],
# # #          "answer": "Good sleep"},

# # #         {"question": "Who can you talk to when feeling stressed?",
# # #          "options": ["Trusted person", "Nobody", "No one", "Stranger online"],
# # #          "answer": "Trusted person"},

# # #         {"question": "Which activity helps you relax?",
# # #          "options": ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
# # #          "answer": "Deep breathing"},

# # #         {"question": "What is a healthy way to manage emotions?",
# # #          "options": ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
# # #          "answer": "Talk about feelings"},

# # #         {"question": "Which habit supports mental wellness?",
# # #          "options": ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
# # #          "answer": "Regular sleep"},

# # #         {"question": "What can improve your mood?",
# # #          "options": ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
# # #          "answer": "Enjoyable activities"},

# # #         {"question": "What does mindfulness mean?",
# # #          "options": ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
# # #          "answer": "Being present"},

# # #         {"question": "Which is a healthy way to handle a problem?",
# # #          "options": ["Ask for support", "Hide every problem", "Panic", "Give up"],
# # #          "answer": "Ask for support"},

# # #         {"question": "Which activity can help you feel calm?",
# # #          "options": ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
# # #          "answer": "Listening to relaxing music"}
# # #     ],

# # #     "Disease Prevention": [
# # #         {"question": "What should you do before eating?",
# # #          "options": ["Wash hands", "Touch face", "Skip washing", "Nothing"],
# # #          "answer": "Wash hands"},

# # #         {"question": "Which habit helps prevent tooth decay?",
# # #          "options": ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
# # #          "answer": "Brush teeth"},

# # #         {"question": "What protects us from many infectious diseases?",
# # #          "options": ["Vaccination", "Junk food", "No sleep", "Skipping water"],
# # #          "answer": "Vaccination"},

# # #         {"question": "Which is a safe drinking water practice?",
# # #          "options": ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
# # #          "answer": "Drink clean water"},

# # #         {"question": "What should you do when you cough or sneeze?",
# # #          "options": ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
# # #          "answer": "Cover mouth and nose"},

# # #         {"question": "How can you help prevent mosquito bites?",
# # #          "options": ["Use mosquito nets", "Keep standing water", "Leave windows open without screens", "Ignore mosquitoes"],
# # #          "answer": "Use mosquito nets"},

# # #         {"question": "Which habit supports good hygiene?",
# # #          "options": ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
# # #          "answer": "Regular bathing"},

# # #         {"question": "Why should food be stored properly?",
# # #          "options": ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
# # #          "answer": "To prevent contamination"},

# # #         {"question": "Which action helps prevent the spread of germs?",
# # #          "options": ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
# # #          "answer": "Wash hands with soap"},

# # #         {"question": "Who should you consult when you are unwell?",
# # #          "options": ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
# # #          "answer": "Healthcare professional"}
# # #     ]
# # # }


# # # # ---------- MAIN WINDOW ----------
# # # root = tk.Tk()
# # # root.title("Health Quiz Game")
# # # root.geometry("850x650")
# # # root.minsize(700, 550)
# # # root.configure(bg=BG)

# # # # ---------- QUIZ VARIABLES ----------
# # # player_name = ""
# # # selected_category = ""
# # # question_index = 0
# # # score = 0
# # # selected_answer = tk.StringVar()
# # # radio_buttons = []

# # # # ---------- COMMON FUNCTIONS ----------
# # # def clear_screen():
# # #     for widget in root.winfo_children():
# # #         widget.destroy()

# # # def create_header(title="HEALTH QUIZ GAME"):
# # #     header = tk.Frame(root, bg=DARK, height=75)
# # #     header.pack(fill="x")
# # #     header.pack_propagate(False)

# # #     tk.Label(
# # #         header,
# # #         text="♥ " + title + " ♥",
# # #         font=("Arial", 22, "bold"),
# # #         bg=DARK,
# # #         fg=WHITE
# # #     ).pack(expand=True)

# # # def create_button(parent, text, command):
# # #     return tk.Button(
# # #         parent,
# # #         text=text,
# # #         command=command,
# # #         font=("Arial", 13, "bold"),
# # #         bg=ORANGE,
# # #         fg=WHITE,
# # #         activebackground=DARK,
# # #         activeforeground=WHITE,
# # #         relief="flat",
# # #         cursor="hand2",
# # #         padx=20,
# # #         pady=12
# # #     )

# # # def create_card(parent):
# # #     card = tk.Frame(parent, bg=WHITE, padx=30, pady=25,
# # #                     highlightbackground=PEACH,
# # #                     highlightthickness=2)
# # #     return card

# # # # ---------- PLAYER SCREEN ----------
# # # def player_screen():
# # #     clear_screen()
# # #     create_header()

# # #     card = create_card(root)
# # #     card.place(relx=0.5, rely=0.53, anchor="center")

# # #     tk.Label(
# # #         card,
# # #         text="Welcome!",
# # #         font=("Arial", 27, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=10)

# # #     tk.Label(
# # #         card,
# # #         text="Enter your name to start the game",
# # #         font=("Arial", 12),
# # #         bg=WHITE,
# # #         fg=TEXT
# # #     ).pack(pady=8)

# # #     name_entry = tk.Entry(
# # #         card,
# # #         font=("Arial", 15),
# # #         width=25,
# # #         justify="center",
# # #         relief="solid",
# # #         bd=1
# # #     )
# # #     name_entry.pack(pady=15)
# # #     name_entry.focus()

# # #     def submit_name():
# # #         global player_name
# # #         player_name = name_entry.get().strip()

# # #         if not player_name:
# # #             messagebox.showwarning("Name Required", "Please enter your name.")
# # #             return

# # #         home_screen()

# # #     create_button(card, "CONTINUE →", submit_name).pack(pady=15)

# # # # ---------- HOME SCREEN ----------
# # # def home_screen():
# # #     clear_screen()
# # #     create_header()

# # #     card = create_card(root)
# # #     card.place(relx=0.5, rely=0.53, anchor="center")

# # #     tk.Label(
# # #         card,
# # #         text=f"Hello, {player_name}!",
# # #         font=("Arial", 24, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=12)

# # #     tk.Label(
# # #         card,
# # #         text="Learn • Play • Stay Healthy",
# # #         font=("Arial", 16),
# # #         bg=WHITE,
# # #         fg=ORANGE
# # #     ).pack(pady=10)

# # #     tk.Label(
# # #         card,
# # #         text="Test your health knowledge with an exciting quiz!",
# # #         font=("Arial", 11),
# # #         bg=WHITE,
# # #         fg=TEXT
# # #     ).pack(pady=10)

# # #     create_button(
# # #         card, "START QUIZ", category_screen
# # #     ).pack(fill="x", pady=12)

# # #     create_button(
# # #         card, "EXIT", root.destroy
# # #     ).pack(fill="x", pady=5)

# # # # ---------- CATEGORY SCREEN ----------
# # # def category_screen():
# # #     clear_screen()
# # #     create_header("SELECT CATEGORY")

# # #     card = create_card(root)
# # #     card.place(relx=0.5, rely=0.53, anchor="center")

# # #     tk.Label(
# # #         card,
# # #         text="Choose Your Topic",
# # #         font=("Arial", 23, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=15)

# # #     for category in quiz_data:
# # #         create_button(
# # #             card,
# # #             category,
# # #             lambda c=category: start_quiz(c)
# # #         ).pack(fill="x", pady=7)

# # #     create_button(card, "← BACK", home_screen).pack(pady=12)

# # # # ---------- START QUIZ ----------
# # # def start_quiz(category):
# # #     global selected_category, question_index, score

# # #     selected_category = category
# # #     question_index = 0
# # #     score = 0

# # #     show_question()

# # # # ---------- SHOW QUESTION ----------
# # # def show_question():
# # #     global selected_answer, radio_buttons

# # #     clear_screen()
# # #     create_header(selected_category.upper())

# # #     questions = quiz_data[selected_category]
# # #     total = len(questions)
# # #     question = questions[question_index]

# # #     top = tk.Frame(root, bg=BG)
# # #     top.pack(fill="x", padx=35, pady=15)

# # #     tk.Label(
# # #         top,
# # #         text=f"Question {question_index + 1} / {total}",
# # #         font=("Arial", 14, "bold"),
# # #         bg=BG,
# # #         fg=DARK
# # #     ).pack(anchor="w")

# # #     progress = ttk.Progressbar(
# # #         top,
# # #         length=500,
# # #         maximum=total,
# # #         value=question_index + 1
# # #     )
# # #     progress.pack(fill="x", pady=8)

# # #     card = create_card(root)
# # #     card.pack(fill="both", expand=True, padx=45, pady=15)

# # #     tk.Label(
# # #         card,
# # #         text=question["question"],
# # #         font=("Arial", 18, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK,
# # #         wraplength=600,
# # #         justify="center"
# # #     ).pack(pady=20)

# # #     selected_answer = tk.StringVar(value="")
# # #     radio_buttons = []

# # #     for option in question["options"]:
# # #         rb = tk.Radiobutton(
# # #             card,
# # #             text=option,
# # #             variable=selected_answer,
# # #             value=option,
# # #             font=("Arial", 13),
# # #             bg=WHITE,
# # #             fg=TEXT,
# # #             activebackground=LIGHT,
# # #             selectcolor=PEACH,
# # #             anchor="w",
# # #             padx=15,
# # #             pady=8
# # #         )
# # #         rb.pack(fill="x", padx=35, pady=4)
# # #         radio_buttons.append(rb)

# # #     create_button(
# # #         card,
# # #         "SUBMIT ANSWER →",
# # #         check_answer
# # #     ).pack(pady=20)

# # # # ---------- CHECK ANSWER ----------
# # # def check_answer():
# # #     global score, question_index

# # #     answer = selected_answer.get()

# # #     if not answer:
# # #         messagebox.showwarning(
# # #             "Select Answer",
# # #             "Please select an answer first."
# # #         )
# # #         return

# # #     correct_answer = quiz_data[selected_category][question_index]["answer"]

# # #     if answer == correct_answer:
# # #         score += 1
# # #         messagebox.showinfo("Result", "Correct Answer! 🎉")
# # #     else:
# # #         messagebox.showinfo(
# # #             "Result",
# # #             f"Incorrect Answer!\nCorrect answer: {correct_answer}"
# # #         )

# # #     question_index += 1

# # #     if question_index < len(quiz_data[selected_category]):
# # #         show_question()
# # #     else:
# # #         result_screen()

# # # # ---------- RESULT SCREEN ----------

# # # def result_screen():
# # #     clear_screen()
# # #     create_header("QUIZ COMPLETED")

# # #     total = len(quiz_data[selected_category])
# # #     percentage = (score / total) * 100
# # #     wrong = total - score

# # #     card = create_card(root)
# # #     card.place(relx=0.5, rely=0.53, anchor="center")

# # #     # Celebration Emoji
# # #     if percentage == 100:
# # #         emoji = "🏆"
# # #         message = "PERFECT SCORE!"
# # #     elif percentage >= 80:
# # #         emoji = "🎉"
# # #         message = "EXCELLENT WORK!"
# # #     elif percentage >= 50:
# # #         emoji = "🌟"
# # #         message = "GREAT JOB!"
# # #     else:
# # #         emoji = "💪"
# # #         message = "KEEP PRACTICING!"

# # #     tk.Label(
# # #         card,
# # #         text=emoji,
# # #         font=("Segoe UI Emoji", 65),
# # #         bg=WHITE
# # #     ).pack(pady=5)

# # #     tk.Label(
# # #         card,
# # #         text="GAME COMPLETED!",
# # #         font=("Arial", 25, "bold"),
# # #         bg=WHITE,
# # #         fg=ORANGE
# # #     ).pack(pady=5)

# # #     tk.Label(
# # #         card,
# # #         text=f"Congratulations, {player_name}!",
# # #         font=("Arial", 16, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=8)

# # #     tk.Label(
# # #         card,
# # #         text=f"Your Score: {score} / {total}",
# # #         font=("Arial", 22, "bold"),
# # #         bg=WHITE,
# # #         fg=ORANGE
# # #     ).pack(pady=8)

# # #     tk.Label(
# # #         card,
# # #         text=f"✅ Correct: {score}     ❌ Wrong: {wrong}",
# # #         font=("Arial", 13, "bold"),
# # #         bg=WHITE,
# # #         fg=TEXT
# # #     ).pack(pady=5)

# # #     tk.Label(
# # #         card,
# # #         text=f"📊 Percentage: {percentage:.0f}%",
# # #         font=("Arial", 14, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=5)

# # #     tk.Label(
# # #         card,
# # #         text=message,
# # #         font=("Arial", 19, "bold"),
# # #         bg=WHITE,
# # #         fg=ORANGE
# # #     ).pack(pady=12)

# # #     tk.Label(
# # #         card,
# # #         text="🌈 Keep Learning • Keep Growing 🌈",
# # #         font=("Arial", 12, "bold"),
# # #         bg=WHITE,
# # #         fg=DARK
# # #     ).pack(pady=5)

# # #     create_button(
# # #         card, "🔄 PLAY AGAIN", category_screen
# # #     ).pack(fill="x", pady=5)

# # #     create_button(
# # #         card, "🏠 HOME", home_screen
# # #     ).pack(fill="x", pady=5)

# # #     create_button(
# # #         card, "🚪 EXIT", root.destroy
# # #     ).pack(fill="x", pady=5)

# # # # ---------- RUN PROGRAM ----------
# # # player_screen()
# # # root.mainloop()


# # import tkinter as tk
# # from tkinter import messagebox, ttk

# # # ---------- SKY BLUE & WHITE THEME ----------
# # BG = "#EFF6FF"
# # DARK = "#1E3A8A"
# # PRIMARY = "#2563EB"
# # LIGHT_BLUE = "#DBEAFE"
# # WHITE = "#FFFFFF"
# # TEXT = "#1E293B"
# # BORDER = "#93C5FD"
# # HOVER = "#1D4ED8"

# # # ---------- QUIZ DATA ----------
# # quiz_data = {
# #     "Nutrition": [
# #         {"question": "Which vitamin do we get from sunlight?",
# #          "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# #          "answer": "Vitamin D"},

# #         {"question": "Which food is rich in protein?",
# #          "options": ["Rice", "Eggs", "Sugar", "Butter"],
# #          "answer": "Eggs"},

# #         {"question": "Which mineral is important for bones?",
# #          "options": ["Iron", "Calcium", "Sodium", "Iodine"],
# #          "answer": "Calcium"},

# #         {"question": "Which fruit is rich in Vitamin C?",
# #          "options": ["Orange", "Banana", "Apple", "Grapes"],
# #          "answer": "Orange"},

# #         {"question": "Which is a healthy drink?",
# #          "options": ["Soft Drink", "Water", "Soda", "Energy Drink"],
# #          "answer": "Water"},

# #         {"question": "Which food gives us energy?",
# #          "options": ["Rice", "Water", "Salt", "Minerals"],
# #          "answer": "Rice"},

# #         {"question": "Which vegetable is rich in Vitamin A?",
# #          "options": ["Carrot", "Potato", "Onion", "Cucumber"],
# #          "answer": "Carrot"},

# #         {"question": "Which nutrient helps build muscles?",
# #          "options": ["Protein", "Sugar", "Salt", "Water"],
# #          "answer": "Protein"},

# #         {"question": "Which of these is a whole grain?",
# #          "options": ["Oats", "Candy", "Chocolate", "Soda"],
# #          "answer": "Oats"},

# #         {"question": "Which food is a good source of calcium?",
# #          "options": ["Milk", "Chips", "Candy", "Cola"],
# #          "answer": "Milk"}
# #     ],

# #     "Fitness": [
# #         {"question": "Which activity improves fitness?",
# #          "options": ["Walking", "Sitting", "Watching TV", "Sleeping"],
# #          "answer": "Walking"},

# #         {"question": "Which exercise improves flexibility?",
# #          "options": ["Yoga", "Gaming", "Sleeping", "Reading"],
# #          "answer": "Yoga"},

# #         {"question": "How many minutes of moderate exercise are recommended weekly for adults?",
# #          "options": ["30", "60", "150", "500"],
# #          "answer": "150"},

# #         {"question": "Which organ pumps blood?",
# #          "options": ["Lungs", "Heart", "Brain", "Stomach"],
# #          "answer": "Heart"},

# #         {"question": "What should you do before exercise?",
# #          "options": ["Warm up", "Sleep", "Eat too much", "Nothing"],
# #          "answer": "Warm up"},

# #         {"question": "Which activity improves heart health?",
# #          "options": ["Cycling", "Sitting", "Gaming", "Watching TV"],
# #          "answer": "Cycling"},

# #         {"question": "Which exercise helps improve balance?",
# #          "options": ["Standing on one leg", "Sleeping", "Reading", "Eating"],
# #          "answer": "Standing on one leg"},

# #         {"question": "Why is stretching useful?",
# #          "options": ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
# #          "answer": "Improves flexibility"},

# #         {"question": "Which is a good daily habit?",
# #          "options": ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
# #          "answer": "Regular movement"},

# #         {"question": "What should you do after exercise?",
# #          "options": ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
# #          "answer": "Cool down"}
# #     ],

# #     "Mental Health": [
# #         {"question": "Which activity can help reduce stress?",
# #          "options": ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
# #          "answer": "Meditation"},

# #         {"question": "Which is important for mental health?",
# #          "options": ["Good sleep", "No rest", "Isolation", "Excessive stress"],
# #          "answer": "Good sleep"},

# #         {"question": "Who can you talk to when feeling stressed?",
# #          "options": ["Trusted person", "Nobody", "No one", "Stranger online"],
# #          "answer": "Trusted person"},

# #         {"question": "Which activity helps you relax?",
# #          "options": ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
# #          "answer": "Deep breathing"},

# #         {"question": "What is a healthy way to manage emotions?",
# #          "options": ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
# #          "answer": "Talk about feelings"},

# #         {"question": "Which habit supports mental wellness?",
# #          "options": ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
# #          "answer": "Regular sleep"},

# #         {"question": "What can improve your mood?",
# #          "options": ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
# #          "answer": "Enjoyable activities"},

# #         {"question": "What does mindfulness mean?",
# #          "options": ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
# #          "answer": "Being present"},

# #         {"question": "Which is a healthy way to handle a problem?",
# #          "options": ["Ask for support", "Hide every problem", "Panic", "Give up"],
# #          "answer": "Ask for support"},

# #         {"question": "Which activity can help you feel calm?",
# #          "options": ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
# #          "answer": "Listening to relaxing music"}
# #     ],

# #     "Disease Prevention": [
# #         {"question": "What should you do before eating?",
# #          "options": ["Wash hands", "Touch face", "Skip washing", "Nothing"],
# #          "answer": "Wash hands"},

# #         {"question": "Which habit helps prevent tooth decay?",
# #          "options": ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
# #          "answer": "Brush teeth"},

# #         {"question": "What protects us from many infectious diseases?",
# #          "options": ["Vaccination", "Junk food", "No sleep", "Skipping water"],
# #          "answer": "Vaccination"},

# #         {"question": "Which is a safe drinking water practice?",
# #          "options": ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
# #          "answer": "Drink clean water"},

# #         {"question": "What should you do when you cough or sneeze?",
# #          "options": ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
# #          "answer": "Cover mouth and nose"},

# #         {"question": "How can you help prevent mosquito bites?",
# #          "options": ["Use mosquito nets", "Keep standing water", "Leave windows open without screens", "Ignore mosquitoes"],
# #          "answer": "Use mosquito nets"},

# #         {"question": "Which habit supports good hygiene?",
# #          "options": ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
# #          "answer": "Regular bathing"},

# #         {"question": "Why should food be stored properly?",
# #          "options": ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
# #          "answer": "To prevent contamination"},

# #         {"question": "Which action helps prevent the spread of germs?",
# #          "options": ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
# #          "answer": "Wash hands with soap"},

# #         {"question": "Who should you consult when you are unwell?",
# #          "options": ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
# #          "answer": "Healthcare professional"}
# #     ]
# # }


# # # ---------- MAIN WINDOW ----------
# # root = tk.Tk()
# # root.title("Health Quiz Game")
# # root.geometry("850x650")
# # root.minsize(700, 550)
# # root.configure(bg=BG)

# # # ---------- QUIZ VARIABLES ----------
# # player_name = ""
# # selected_category = ""
# # question_index = 0
# # score = 0
# # selected_answer = tk.StringVar()
# # radio_buttons = []


# # # ---------- COMMON FUNCTIONS ----------
# # def clear_screen():
# #     for widget in root.winfo_children():
# #         widget.destroy()


# # def create_header(title="HEALTH QUIZ GAME"):
# #     header = tk.Frame(root, bg=DARK, height=75)
# #     header.pack(fill="x")
# #     header.pack_propagate(False)

# #     tk.Label(
# #         header,
# #         text="♥ " + title + " ♥",
# #         font=("Arial", 22, "bold"),
# #         bg=DARK,
# #         fg=WHITE
# #     ).pack(expand=True)


# # def create_button(parent, text, command):
# #     btn = tk.Button(
# #         parent,
# #         text=text,
# #         command=command,
# #         font=("Arial", 13, "bold"),
# #         bg=PRIMARY,
# #         fg=WHITE,
# #         activebackground=HOVER,
# #         activeforeground=WHITE,
# #         relief="flat",
# #         cursor="hand2",
# #         padx=20,
# #         pady=12,
# #         bd=0
# #     )

# #     btn.bind("<Enter>", lambda e: btn.config(bg=HOVER))
# #     btn.bind("<Leave>", lambda e: btn.config(bg=PRIMARY))

# #     return btn


# # def create_card(parent):
# #     return tk.Frame(
# #         parent,
# #         bg=WHITE,
# #         padx=30,
# #         pady=25,
# #         highlightbackground=BORDER,
# #         highlightthickness=2
# #     )


# # # ---------- PLAYER SCREEN ----------
# # def player_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Welcome!",
# #         font=("Arial", 27, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Enter your name to start the game",
# #         font=("Arial", 12),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=8)

# #     name_entry = tk.Entry(
# #         card,
# #         font=("Arial", 15),
# #         width=25,
# #         justify="center",
# #         relief="solid",
# #         bd=1,
# #         highlightbackground=BORDER,
# #         highlightcolor=PRIMARY,
# #         highlightthickness=1
# #     )
# #     name_entry.pack(pady=15)
# #     name_entry.focus()

# #     def submit_name():
# #         global player_name

# #         player_name = name_entry.get().strip()

# #         if not player_name:
# #             messagebox.showwarning(
# #                 "Name Required",
# #                 "Please enter your name."
# #             )
# #             return

# #         home_screen()

# #     create_button(
# #         card, "CONTINUE →", submit_name
# #     ).pack(pady=15)


# # # ---------- HOME SCREEN ----------
# # def home_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text=f"Hello, {player_name}!",
# #         font=("Arial", 24, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=12)

# #     tk.Label(
# #         card,
# #         text="Learn • Play • Stay Healthy",
# #         font=("Arial", 16),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Test your health knowledge with an exciting quiz!",
# #         font=("Arial", 11),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=10)

# #     create_button(
# #         card, "START QUIZ", category_screen
# #     ).pack(fill="x", pady=12)

# #     create_button(
# #         card, "EXIT", root.destroy
# #     ).pack(fill="x", pady=5)


# # # ---------- CATEGORY SCREEN ----------
# # def category_screen():
# #     clear_screen()
# #     create_header("SELECT CATEGORY")

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Choose Your Topic",
# #         font=("Arial", 23, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=15)

# #     for category in quiz_data:
# #         create_button(
# #             card,
# #             category,
# #             lambda c=category: start_quiz(c)
# #         ).pack(fill="x", pady=7)

# #     create_button(
# #         card, "← BACK", home_screen
# #     ).pack(pady=12)


# # # ---------- START QUIZ ----------
# # def start_quiz(category):
# #     global selected_category, question_index, score

# #     selected_category = category
# #     question_index = 0
# #     score = 0

# #     show_question()


# # # ---------- SHOW QUESTION ----------
# # def show_question():
# #     global selected_answer, radio_buttons

# #     clear_screen()
# #     create_header(selected_category.upper())

# #     questions = quiz_data[selected_category]
# #     total = len(questions)
# #     question = questions[question_index]

# #     top = tk.Frame(root, bg=BG)
# #     top.pack(fill="x", padx=35, pady=15)

# #     tk.Label(
# #         top,
# #         text=f"Question {question_index + 1} / {total}",
# #         font=("Arial", 14, "bold"),
# #         bg=BG,
# #         fg=DARK
# #     ).pack(anchor="w")

# #     style = ttk.Style()
# #     style.theme_use("clam")
# #     style.configure(
# #         "Blue.Horizontal.TProgressbar",
# #         troughcolor=LIGHT_BLUE,
# #         background=PRIMARY,
# #         thickness=12
# #     )

# #     progress = ttk.Progressbar(
# #         top,
# #         style="Blue.Horizontal.TProgressbar",
# #         length=500,
# #         maximum=total,
# #         value=question_index + 1
# #     )
# #     progress.pack(fill="x", pady=8)

# #     card = create_card(root)
# #     card.pack(
# #         fill="both",
# #         expand=True,
# #         padx=45,
# #         pady=15
# #     )

# #     tk.Label(
# #         card,
# #         text=question["question"],
# #         font=("Arial", 18, "bold"),
# #         bg=WHITE,
# #         fg=DARK,
# #         wraplength=600,
# #         justify="center"
# #     ).pack(pady=20)

# #     selected_answer = tk.StringVar(value="")
# #     radio_buttons = []

# #     for option in question["options"]:
# #         rb = tk.Radiobutton(
# #             card,
# #             text=option,
# #             variable=selected_answer,
# #             value=option,
# #             font=("Arial", 13),
# #             bg=WHITE,
# #             fg=TEXT,
# #             activebackground=LIGHT_BLUE,
# #             selectcolor=LIGHT_BLUE,
# #             anchor="w",
# #             padx=15,
# #             pady=8,
# #             cursor="hand2"
# #         )

# #         rb.pack(fill="x", padx=35, pady=4)
# #         radio_buttons.append(rb)

# #     create_button(
# #         card,
# #         "SUBMIT ANSWER →",
# #         check_answer
# #     ).pack(pady=20)


# # # ---------- CHECK ANSWER ----------
# # def check_answer():
# #     global score, question_index

# #     answer = selected_answer.get()

# #     if not answer:
# #         messagebox.showwarning(
# #             "Select Answer",
# #             "Please select an answer first."
# #         )
# #         return

# #     correct_answer = quiz_data[
# #         selected_category
# #     ][question_index]["answer"]

# #     if answer == correct_answer:
# #         score += 1

# #         messagebox.showinfo(
# #             "Result",
# #             "Correct Answer! 🎉"
# #         )

# #     else:
# #         messagebox.showinfo(
# #             "Result",
# #             f"Incorrect Answer!\nCorrect answer: {correct_answer}"
# #         )

# #     question_index += 1

# #     if question_index < len(quiz_data[selected_category]):
# #         show_question()

# #     else:
# #         result_screen()


# # # ---------- RESULT SCREEN ----------
# # def result_screen():
# #     clear_screen()
# #     create_header("QUIZ COMPLETED")

# #     total = len(quiz_data[selected_category])
# #     percentage = (score / total) * 100
# #     wrong = total - score

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     if percentage == 100:
# #         emoji = "🏆"
# #         message = "PERFECT SCORE!"

# #     elif percentage >= 80:
# #         emoji = "🎉"
# #         message = "EXCELLENT WORK!"

# #     elif percentage >= 50:
# #         emoji = "🌟"
# #         message = "GREAT JOB!"

# #     else:
# #         emoji = "💪"
# #         message = "KEEP PRACTICING!"

# #     tk.Label(
# #         card,
# #         text=emoji,
# #         font=("Segoe UI Emoji", 65),
# #         bg=WHITE
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text="GAME COMPLETED!",
# #         font=("Arial", 25, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"Congratulations, {player_name}!",
# #         font=("Arial", 16, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=8)

# #     tk.Label(
# #         card,
# #         text=f"Your Score: {score} / {total}",
# #         font=("Arial", 22, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=8)

# #     tk.Label(
# #         card,
# #         text=f"✅ Correct: {score}     ❌ Wrong: {wrong}",
# #         font=("Arial", 13, "bold"),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"📊 Percentage: {percentage:.0f}%",
# #         font=("Arial", 14, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=message,
# #         font=("Arial", 19, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=12)

# #     tk.Label(
# #         card,
# #         text="🌈 Keep Learning • Keep Growing 🌈",
# #         font=("Arial", 12, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=5)

# #     create_button(
# #         card, "🔄 PLAY AGAIN", category_screen
# #     ).pack(fill="x", pady=5)

# #     create_button(
# #         card, "🏠 HOME", home_screen
# #     ).pack(fill="x", pady=5)

# #     create_button(
# #         card, "🚪 EXIT", root.destroy
# #     ).pack(fill="x", pady=5)


# # # ---------- RUN PROGRAM ----------
# # player_screen()
# # root.mainloop()


# # import tkinter as tk
# # from tkinter import messagebox, ttk

# # # ---------- SKY BLUE & WHITE THEME ----------
# # BG = "#EFF6FF"
# # DARK = "#1E3A8A"
# # PRIMARY = "#2563EB"
# # LIGHT_BLUE = "#DBEAFE"
# # WHITE = "#FFFFFF"
# # TEXT = "#1E293B"
# # BORDER = "#93C5FD"
# # HOVER = "#1D4ED8"
# # RED = "#DC2626"

# # # ---------- TIMER SETTINGS ----------
# # TIME_LIMIT = 30
# # time_left = TIME_LIMIT
# # timer_job = None

# # # ---------- QUIZ DATA ----------
# # quiz_data = {
# #     "Nutrition": [
# #         {"question": "Which vitamin do we get from sunlight?",
# #          "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# #          "answer": "Vitamin D"},
# #         {"question": "Which food is rich in protein?",
# #          "options": ["Rice", "Eggs", "Sugar", "Butter"],
# #          "answer": "Eggs"},
# #         {"question": "Which mineral is important for bones?",
# #          "options": ["Iron", "Calcium", "Sodium", "Iodine"],
# #          "answer": "Calcium"},
# #         {"question": "Which fruit is rich in Vitamin C?",
# #          "options": ["Orange", "Banana", "Apple", "Grapes"],
# #          "answer": "Orange"},
# #         {"question": "Which is a healthy drink?",
# #          "options": ["Soft Drink", "Water", "Soda", "Energy Drink"],
# #          "answer": "Water"},
# #         {"question": "Which food gives us energy?",
# #          "options": ["Rice", "Water", "Salt", "Minerals"],
# #          "answer": "Rice"},
# #         {"question": "Which vegetable is rich in Vitamin A?",
# #          "options": ["Carrot", "Potato", "Onion", "Cucumber"],
# #          "answer": "Carrot"},
# #         {"question": "Which nutrient helps build muscles?",
# #          "options": ["Protein", "Sugar", "Salt", "Water"],
# #          "answer": "Protein"},
# #         {"question": "Which of these is a whole grain?",
# #          "options": ["Oats", "Candy", "Chocolate", "Soda"],
# #          "answer": "Oats"},
# #         {"question": "Which food is a good source of calcium?",
# #          "options": ["Milk", "Chips", "Candy", "Cola"],
# #          "answer": "Milk"}
# #     ],

# #     "Fitness": [
# #         {"question": "Which activity improves fitness?",
# #          "options": ["Walking", "Sitting", "Watching TV", "Sleeping"],
# #          "answer": "Walking"},
# #         {"question": "Which exercise improves flexibility?",
# #          "options": ["Yoga", "Gaming", "Sleeping", "Reading"],
# #          "answer": "Yoga"},
# #         {"question": "How many minutes of moderate exercise are recommended weekly for adults?",
# #          "options": ["30", "60", "150", "500"],
# #          "answer": "150"},
# #         {"question": "Which organ pumps blood?",
# #          "options": ["Lungs", "Heart", "Brain", "Stomach"],
# #          "answer": "Heart"},
# #         {"question": "What should you do before exercise?",
# #          "options": ["Warm up", "Sleep", "Eat too much", "Nothing"],
# #          "answer": "Warm up"},
# #         {"question": "Which activity improves heart health?",
# #          "options": ["Cycling", "Sitting", "Gaming", "Watching TV"],
# #          "answer": "Cycling"},
# #         {"question": "Which exercise helps improve balance?",
# #          "options": ["Standing on one leg", "Sleeping", "Reading", "Eating"],
# #          "answer": "Standing on one leg"},
# #         {"question": "Why is stretching useful?",
# #          "options": ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
# #          "answer": "Improves flexibility"},
# #         {"question": "Which is a good daily habit?",
# #          "options": ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
# #          "answer": "Regular movement"},
# #         {"question": "What should you do after exercise?",
# #          "options": ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
# #          "answer": "Cool down"}
# #     ],

# #     "Mental Health": [
# #         {"question": "Which activity can help reduce stress?",
# #          "options": ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
# #          "answer": "Meditation"},
# #         {"question": "Which is important for mental health?",
# #          "options": ["Good sleep", "No rest", "Isolation", "Excessive stress"],
# #          "answer": "Good sleep"},
# #         {"question": "Who can you talk to when feeling stressed?",
# #          "options": ["Trusted person", "Nobody", "No one", "Stranger online"],
# #          "answer": "Trusted person"},
# #         {"question": "Which activity helps you relax?",
# #          "options": ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
# #          "answer": "Deep breathing"},
# #         {"question": "What is a healthy way to manage emotions?",
# #          "options": ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
# #          "answer": "Talk about feelings"},
# #         {"question": "Which habit supports mental wellness?",
# #          "options": ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
# #          "answer": "Regular sleep"},
# #         {"question": "What can improve your mood?",
# #          "options": ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
# #          "answer": "Enjoyable activities"},
# #         {"question": "What does mindfulness mean?",
# #          "options": ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
# #          "answer": "Being present"},
# #         {"question": "Which is a healthy way to handle a problem?",
# #          "options": ["Ask for support", "Hide every problem", "Panic", "Give up"],
# #          "answer": "Ask for support"},
# #         {"question": "Which activity can help you feel calm?",
# #          "options": ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
# #          "answer": "Listening to relaxing music"}
# #     ],

# #     "Disease Prevention": [
# #         {"question": "What should you do before eating?",
# #          "options": ["Wash hands", "Touch face", "Skip washing", "Nothing"],
# #          "answer": "Wash hands"},
# #         {"question": "Which habit helps prevent tooth decay?",
# #          "options": ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
# #          "answer": "Brush teeth"},
# #         {"question": "What protects us from many infectious diseases?",
# #          "options": ["Vaccination", "Junk food", "No sleep", "Skipping water"],
# #          "answer": "Vaccination"},
# #         {"question": "Which is a safe drinking water practice?",
# #          "options": ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
# #          "answer": "Drink clean water"},
# #         {"question": "What should you do when you cough or sneeze?",
# #          "options": ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
# #          "answer": "Cover mouth and nose"},
# #         {"question": "How can you help prevent mosquito bites?",
# #          "options": ["Use mosquito nets", "Keep standing water", "Leave windows open without screens", "Ignore mosquitoes"],
# #          "answer": "Use mosquito nets"},
# #         {"question": "Which habit supports good hygiene?",
# #          "options": ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
# #          "answer": "Regular bathing"},
# #         {"question": "Why should food be stored properly?",
# #          "options": ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
# #          "answer": "To prevent contamination"},
# #         {"question": "Which action helps prevent the spread of germs?",
# #          "options": ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
# #          "answer": "Wash hands with soap"},
# #         {"question": "Who should you consult when you are unwell?",
# #          "options": ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
# #          "answer": "Healthcare professional"}
# #     ]
# # }


# # # ---------- MAIN WINDOW ----------
# # root = tk.Tk()
# # root.title("Health Quiz Game")
# # root.geometry("850x650")
# # root.minsize(700, 550)
# # root.configure(bg=BG)

# # # ---------- QUIZ VARIABLES ----------
# # player_name = ""
# # selected_category = ""
# # question_index = 0
# # score = 0
# # selected_answer = tk.StringVar()
# # timer_job = None
# # time_left = TIME_LIMIT
# # radio_buttons = []
# # answer_locked = False


# # # ---------- COMMON FUNCTIONS ----------
# # def cancel_timer():
# #     global timer_job

# #     if timer_job is not None:
# #         root.after_cancel(timer_job)
# #         timer_job = None


# # def clear_screen():
# #     cancel_timer()

# #     for widget in root.winfo_children():
# #         widget.destroy()


# # def create_header(title="HEALTH QUIZ GAME"):
# #     header = tk.Frame(root, bg=DARK, height=75)
# #     header.pack(fill="x")
# #     header.pack_propagate(False)

# #     tk.Label(
# #         header,
# #         text="♥ " + title + " ♥",
# #         font=("Arial", 22, "bold"),
# #         bg=DARK,
# #         fg=WHITE
# #     ).pack(expand=True)


# # def create_button(parent, text, command):
# #     btn = tk.Button(
# #         parent,
# #         text=text,
# #         command=command,
# #         font=("Arial", 13, "bold"),
# #         bg=PRIMARY,
# #         fg=WHITE,
# #         activebackground=HOVER,
# #         activeforeground=WHITE,
# #         relief="flat",
# #         cursor="hand2",
# #         padx=20,
# #         pady=12,
# #         bd=0
# #     )

# #     btn.bind("<Enter>", lambda e: btn.config(bg=HOVER))
# #     btn.bind("<Leave>", lambda e: btn.config(bg=PRIMARY))

# #     return btn


# # def create_card(parent):
# #     return tk.Frame(
# #         parent,
# #         bg=WHITE,
# #         padx=30,
# #         pady=25,
# #         highlightbackground=BORDER,
# #         highlightthickness=2
# #     )


# # # ---------- PLAYER SCREEN ----------
# # def player_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Welcome!",
# #         font=("Arial", 27, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Enter your name to start the game",
# #         font=("Arial", 12),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=8)

# #     name_entry = tk.Entry(
# #         card,
# #         font=("Arial", 15),
# #         width=25,
# #         justify="center",
# #         relief="solid",
# #         bd=1,
# #         highlightbackground=BORDER,
# #         highlightcolor=PRIMARY,
# #         highlightthickness=1
# #     )
# #     name_entry.pack(pady=15)
# #     name_entry.focus()

# #     def submit_name():
# #         global player_name

# #         player_name = name_entry.get().strip()

# #         if not player_name:
# #             messagebox.showwarning(
# #                 "Name Required",
# #                 "Please enter your name."
# #             )
# #             return

# #         home_screen()

# #     create_button(
# #         card, "CONTINUE →", submit_name
# #     ).pack(pady=15)



# # # ---------- HOME SCREEN ----------
# # def home_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text=f"Hello, {player_name}!",
# #         font=("Arial", 24, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=12)

# #     tk.Label(
# #         card,
# #         text="Learn • Play • Stay Healthy",
# #         font=("Arial", 16),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Test your health knowledge with an exciting quiz!",
# #         font=("Arial", 11),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=10)

# #     create_button(
# #         card, "START QUIZ", category_screen
# #     ).pack(fill="x", pady=12)

# #     create_button(
# #         card, "EXIT", root.destroy
# #     ).pack(fill="x", pady=5)


# # # ---------- CATEGORY SCREEN ----------
# # def category_screen():
# #     clear_screen()
# #     create_header("SELECT CATEGORY")

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Choose Your Topic",
# #         font=("Arial", 23, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=15)

# #     for category in quiz_data:
# #         create_button(
# #             card,
# #             category,
# #             lambda c=category: start_quiz(c)
# #         ).pack(fill="x", pady=7)

# #     create_button(
# #         card, "← BACK", home_screen
# #     ).pack(pady=12)


# # # ---------- START QUIZ ----------
# # def start_quiz(category):
# #     global selected_category, question_index, score

# #     selected_category = category
# #     question_index = 0
# #     score = 0

# #     show_question()


# # # ---------- SHOW QUESTION ----------
# # def show_question():
# #     global selected_answer, radio_buttons
# #     global time_left, answer_locked

# #     clear_screen()
# #     create_header(selected_category.upper())

# #     questions = quiz_data[selected_category]
# #     total = len(questions)
# #     question = questions[question_index]

# #     answer_locked = False
# #     time_left = TIME_LIMIT

# #     top = tk.Frame(root, bg=BG)
# #     top.pack(fill="x", padx=35, pady=15)

# #     tk.Label(
# #         top,
# #         text=f"Question {question_index + 1} / {total}",
# #         font=("Arial", 14, "bold"),
# #         bg=BG,
# #         fg=DARK
# #     ).pack(anchor="w")

# #     # QUESTION PROGRESS
# #     style = ttk.Style()
# #     style.theme_use("clam")
# #     style.configure(
# #         "Blue.Horizontal.TProgressbar",
# #         troughcolor=LIGHT_BLUE,
# #         background=PRIMARY,
# #         thickness=12
# #     )

# #     progress = ttk.Progressbar(
# #         top,
# #         style="Blue.Horizontal.TProgressbar",
# #         length=500,
# #         maximum=total,
# #         value=question_index + 1
# #     )
# #     progress.pack(fill="x", pady=8)

# #     # TIMER DISPLAY
# #     timer_label = tk.Label(
# #         top,
# #         text=f"⏱ Time Left: {TIME_LIMIT} Seconds",
# #         font=("Arial", 16, "bold"),
# #         bg=BG,
# #         fg=PRIMARY
# #     )
# #     timer_label.pack(pady=8)

# #     timer_progress = ttk.Progressbar(
# #         top,
# #         style="Blue.Horizontal.TProgressbar",
# #         maximum=TIME_LIMIT,
# #         value=TIME_LIMIT
# #     )
# #     timer_progress.pack(fill="x", pady=4)

# #     card = create_card(root)
# #     card.pack(
# #         fill="both",
# #         expand=True,
# #         padx=45,
# #         pady=15
# #     )

# #     tk.Label(
# #         card,
# #         text=question["question"],
# #         font=("Arial", 18, "bold"),
# #         bg=WHITE,
# #         fg=DARK,
# #         wraplength=600,
# #         justify="center"
# #     ).pack(pady=20)

# #     selected_answer = tk.StringVar(value="")
# #     radio_buttons = []

# #     for option in question["options"]:
# #         rb = tk.Radiobutton(
# #             card,
# #             text=option,
# #             variable=selected_answer,
# #             value=option,
# #             font=("Arial", 13),
# #             bg=WHITE,
# #             fg=TEXT,
# #             activebackground=LIGHT_BLUE,
# #             selectcolor=LIGHT_BLUE,
# #             anchor="w",
# #             padx=15,
# #             pady=8,
# #             cursor="hand2"
# #         )

# #         rb.pack(fill="x", padx=35, pady=4)
# #         radio_buttons.append(rb)

# #     submit_btn = create_button(
# #         card,
# #         "SUBMIT ANSWER →",
# #         check_answer
# #     )
# #     submit_btn.pack(pady=20)

# #     # START COUNTDOWN
# #     update_timer(timer_label, timer_progress)


# # # ---------- UPDATE TIMER ----------
# # def update_timer(timer_label, timer_progress):
# #     global time_left, timer_job

# #     if time_left <= 0:
# #         timer_job = None
# #         time_up()
# #         return

# #     timer_label.config(
# #         text=f"⏱ Time Left: {time_left} Seconds",
# #         fg=RED if time_left <= 10 else PRIMARY
# #     )

# #     timer_progress["value"] = time_left

# #     time_left -= 1

# #     timer_job = root.after(
# #         1000,
# #         lambda: update_timer(timer_label, timer_progress)
# #     )


# # # ---------- TIME UP ----------
# # def time_up():
# #     global question_index, answer_locked

# #     if answer_locked:
# #         return

# #     answer_locked = True
# #     cancel_timer()

# #     correct_answer = quiz_data[
# #         selected_category
# #     ][question_index]["answer"]

# #     messagebox.showwarning(
# #         "Time Up! ⏰",
# #         f"Sorry, time is over!\nCorrect answer: {correct_answer}"
# #     )

# #     next_question()


# # # ---------- CHECK ANSWER ----------
# # def check_answer():
# #     global score, answer_locked

# #     if answer_locked:
# #         return

# #     answer = selected_answer.get()

# #     if not answer:
# #         messagebox.showwarning(
# #             "Select Answer",
# #             "Please select an answer first."
# #         )
# #         return

# #     answer_locked = True
# #     cancel_timer()

# #     correct_answer = quiz_data[
# #         selected_category
# #     ][question_index]["answer"]

# #     if answer == correct_answer:
# #         score += 1

# #         messagebox.showinfo(
# #             "Result",
# #             "Correct Answer! 🎉"
# #         )

# #     else:
# #         messagebox.showinfo(
# #             "Result",
# #             f"Incorrect Answer!\nCorrect answer: {correct_answer}"
# #         )

# #     next_question()


# # # ---------- NEXT QUESTION ----------
# # def next_question():
# #     global question_index

# #     question_index += 1

# #     if question_index < len(quiz_data[selected_category]):
# #         show_question()
# #     else:
# #         result_screen()


# # # ---------- RESULT SCREEN ----------
# # def result_screen():
# #     clear_screen()
# #     create_header("QUIZ COMPLETED")

# #     total = len(quiz_data[selected_category])
# #     percentage = (score / total) * 100
# #     wrong = total - score

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     if percentage == 100:
# #         emoji = "🏆"
# #         message = "PERFECT SCORE!"

# #     elif percentage >= 80:
# #         emoji = "🎉"
# #         message = "EXCELLENT WORK!"

# #     elif percentage >= 50:
# #         emoji = "🌟"
# #         message = "GREAT JOB!"

# #     else:
# #         emoji = "💪"
# #         message = "KEEP PRACTICING!"

# #     tk.Label(
# #         card,
# #         text=emoji,
# #         font=("Segoe UI Emoji", 65),
# #         bg=WHITE
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text="GAME COMPLETED!",
# #         font=("Arial", 25, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"Congratulations, {player_name}!",
# #         font=("Arial", 16, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=8)

# #     tk.Label(
# #         card,
# #         text=f"Your Score: {score} / {total}",
# #         font=("Arial", 22, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=8)

# #     tk.Label(
# #         card,
# #         text=f"✅ Correct: {score}     ❌ Wrong: {wrong}",
# #         font=("Arial", 13, "bold"),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"📊 Percentage: {percentage:.0f}%",
# #         font=("Arial", 14, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=message,
# #         font=("Arial", 19, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=12)

# #     tk.Label(
# #         card,
# #         text="🌈 Keep Learning • Keep Growing 🌈",
# #         font=("Arial", 12, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=5)

# #     create_button(
# #         card, "🔄 PLAY AGAIN", category_screen
# #     ).pack(fill="x", pady=5)

# #     create_button(
# #         card, "🏠 HOME", home_screen
# #     ).pack(fill="x", pady=5)

# #     create_button(
# #         card, "🚪 EXIT", root.destroy
# #     ).pack(fill="x", pady=5)


# # # ---------- RUN PROGRAM ----------
# # player_screen()
# # root.mainloop()


# # import tkinter as tk
# # from tkinter import messagebox, ttk
# # import json
# # import os

# # # ---------- SKY BLUE & WHITE THEME ----------
# # BG = "#EFF6FF"
# # DARK = "#1E3A8A"
# # PRIMARY = "#2563EB"
# # LIGHT_BLUE = "#DBEAFE"
# # WHITE = "#FFFFFF"
# # TEXT = "#1E293B"
# # BORDER = "#93C5FD"
# # HOVER = "#1D4ED8"
# # RED = "#DC2626"

# # # ---------- TIMER SETTINGS ----------
# # TIME_LIMIT = 30
# # time_left = TIME_LIMIT
# # timer_job = None

# # # ---------- HIGH SCORE SETTINGS ----------
# # HIGH_SCORE_FILE = "health_quiz_highscore.json"

# # def load_high_score():
# #     try:
# #         if os.path.exists(HIGH_SCORE_FILE):
# #             with open(HIGH_SCORE_FILE, "r") as file:
# #                 return json.load(file)
# #     except (json.JSONDecodeError, OSError):
# #         pass

# #     return {"score": 0, "name": "None"}

# # def save_high_score(name, score):
# #     data = {
# #         "score": score,
# #         "name": name
# #     }

# #     try:
# #         with open(HIGH_SCORE_FILE, "w") as file:
# #             json.dump(data, file)
# #     except OSError:
# #         messagebox.showwarning(
# #             "High Score",
# #             "Could not save high score."
# #         )

# # high_score_data = load_high_score()

# # # ---------- QUIZ DATA ----------
# # quiz_data = {
# #     "Nutrition": [
# #         {"question": "Which vitamin do we get from sunlight?",
# #          "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
# #          "answer": "Vitamin D"},
# #         {"question": "Which food is rich in protein?",
# #          "options": ["Rice", "Eggs", "Sugar", "Butter"],
# #          "answer": "Eggs"},
# #         {"question": "Which mineral is important for bones?",
# #          "options": ["Iron", "Calcium", "Sodium", "Iodine"],
# #          "answer": "Calcium"},
# #         {"question": "Which fruit is rich in Vitamin C?",
# #          "options": ["Orange", "Banana", "Apple", "Grapes"],
# #          "answer": "Orange"},
# #         {"question": "Which is a healthy drink?",
# #          "options": ["Soft Drink", "Water", "Soda", "Energy Drink"],
# #          "answer": "Water"},
# #         {"question": "Which food gives us energy?",
# #          "options": ["Rice", "Water", "Salt", "Minerals"],
# #          "answer": "Rice"},
# #         {"question": "Which vegetable is rich in Vitamin A?",
# #          "options": ["Carrot", "Potato", "Onion", "Cucumber"],
# #          "answer": "Carrot"},
# #         {"question": "Which nutrient helps build muscles?",
# #          "options": ["Protein", "Sugar", "Salt", "Water"],
# #          "answer": "Protein"},
# #         {"question": "Which of these is a whole grain?",
# #          "options": ["Oats", "Candy", "Chocolate", "Soda"],
# #          "answer": "Oats"},
# #         {"question": "Which food is a good source of calcium?",
# #          "options": ["Milk", "Chips", "Candy", "Cola"],
# #          "answer": "Milk"}
# #     ],

# #     "Fitness": [
# #         {"question": "Which activity improves fitness?",
# #          "options": ["Walking", "Sitting", "Watching TV", "Sleeping"],
# #          "answer": "Walking"},
# #         {"question": "Which exercise improves flexibility?",
# #          "options": ["Yoga", "Gaming", "Sleeping", "Reading"],
# #          "answer": "Yoga"},
# #         {"question": "How many minutes of moderate exercise are recommended weekly for adults?",
# #          "options": ["30", "60", "150", "500"],
# #          "answer": "150"},
# #         {"question": "Which organ pumps blood?",
# #          "options": ["Lungs", "Heart", "Brain", "Stomach"],
# #          "answer": "Heart"},
# #         {"question": "What should you do before exercise?",
# #          "options": ["Warm up", "Sleep", "Eat too much", "Nothing"],
# #          "answer": "Warm up"},
# #         {"question": "Which activity improves heart health?",
# #          "options": ["Cycling", "Sitting", "Gaming", "Watching TV"],
# #          "answer": "Cycling"},
# #         {"question": "Which exercise helps improve balance?",
# #          "options": ["Standing on one leg", "Sleeping", "Reading", "Eating"],
# #          "answer": "Standing on one leg"},
# #         {"question": "Why is stretching useful?",
# #          "options": ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
# #          "answer": "Improves flexibility"},
# #         {"question": "Which is a good daily habit?",
# #          "options": ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
# #          "answer": "Regular movement"},
# #         {"question": "What should you do after exercise?",
# #          "options": ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
# #          "answer": "Cool down"}
# #     ],

# #     "Mental Health": [
# #         {"question": "Which activity can help reduce stress?",
# #          "options": ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
# #          "answer": "Meditation"},
# #         {"question": "Which is important for mental health?",
# #          "options": ["Good sleep", "No rest", "Isolation", "Excessive stress"],
# #          "answer": "Good sleep"},
# #         {"question": "Who can you talk to when feeling stressed?",
# #          "options": ["Trusted person", "Nobody", "No one", "Stranger online"],
# #          "answer": "Trusted person"},
# #         {"question": "Which activity helps you relax?",
# #          "options": ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
# #          "answer": "Deep breathing"},
# #         {"question": "What is a healthy way to manage emotions?",
# #          "options": ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
# #          "answer": "Talk about feelings"},
# #         {"question": "Which habit supports mental wellness?",
# #          "options": ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
# #          "answer": "Regular sleep"},
# #         {"question": "What can improve your mood?",
# #          "options": ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
# #          "answer": "Enjoyable activities"},
# #         {"question": "What does mindfulness mean?",
# #          "options": ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
# #          "answer": "Being present"},
# #         {"question": "Which is a healthy way to handle a problem?",
# #          "options": ["Ask for support", "Hide every problem", "Panic", "Give up"],
# #          "answer": "Ask for support"},
# #         {"question": "Which activity can help you feel calm?",
# #          "options": ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
# #          "answer": "Listening to relaxing music"}
# #     ],

# #     "Disease Prevention": [
# #         {"question": "What should you do before eating?",
# #          "options": ["Wash hands", "Touch face", "Skip washing", "Nothing"],
# #          "answer": "Wash hands"},
# #         {"question": "Which habit helps prevent tooth decay?",
# #          "options": ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
# #          "answer": "Brush teeth"},
# #         {"question": "What protects us from many infectious diseases?",
# #          "options": ["Vaccination", "Junk food", "No sleep", "Skipping water"],
# #          "answer": "Vaccination"},
# #         {"question": "Which is a safe drinking water practice?",
# #          "options": ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
# #          "answer": "Drink clean water"},
# #         {"question": "What should you do when you cough or sneeze?",
# #          "options": ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
# #          "answer": "Cover mouth and nose"},
# #         {"question": "How can you help prevent mosquito bites?",
# #          "options": ["Use mosquito nets", "Keep standing water", "Leave windows open without screens", "Ignore mosquitoes"],
# #          "answer": "Use mosquito nets"},
# #         {"question": "Which habit supports good hygiene?",
# #          "options": ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
# #          "answer": "Regular bathing"},
# #         {"question": "Why should food be stored properly?",
# #          "options": ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
# #          "answer": "To prevent contamination"},
# #         {"question": "Which action helps prevent the spread of germs?",
# #          "options": ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
# #          "answer": "Wash hands with soap"},
# #         {"question": "Who should you consult when you are unwell?",
# #          "options": ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
# #          "answer": "Healthcare professional"}
# #     ]
# # }

# # # ---------- MAIN WINDOW ----------
# # root = tk.Tk()
# # root.title("Health Quiz Game")
# # root.geometry("850x650")
# # root.minsize(700, 550)
# # root.configure(bg=BG)

# # # ---------- QUIZ VARIABLES ----------
# # player_name = ""
# # selected_category = ""
# # question_index = 0
# # score = 0
# # time_left = TIME_LIMIT
# # timer_job = None
# # answer_locked = False

# # # ---------- COMMON FUNCTIONS ----------

# # def cancel_timer():
# #     global timer_job

# #     if timer_job is not None:
# #         try:
# #             root.after_cancel(timer_job)
# #         except tk.TclError:
# #             pass

# #         timer_job = None


# # def clear_screen():
# #     cancel_timer()

# #     for widget in root.winfo_children():
# #         widget.destroy()


# # def create_header(title="HEALTH QUIZ GAME"):
# #     header = tk.Frame(root, bg=DARK, height=75)
# #     header.pack(fill="x")
# #     header.pack_propagate(False)

# #     tk.Label(
# #         header,
# #         text="♥ " + title + " ♥",
# #         font=("Arial", 22, "bold"),
# #         bg=DARK,
# #         fg=WHITE
# #     ).pack(expand=True)


# # def create_button(parent, text, command):
# #     btn = tk.Button(
# #         parent,
# #         text=text,
# #         command=command,
# #         font=("Arial", 13, "bold"),
# #         bg=PRIMARY,
# #         fg=WHITE,
# #         activebackground=HOVER,
# #         activeforeground=WHITE,
# #         relief="flat",
# #         cursor="hand2",
# #         padx=20,
# #         pady=12,
# #         bd=0
# #     )

# #     btn.bind("<Enter>", lambda e: btn.config(bg=HOVER))
# #     btn.bind("<Leave>", lambda e: btn.config(bg=PRIMARY))

# #     return btn


# # def create_card(parent):
# #     return tk.Frame(
# #         parent,
# #         bg=WHITE,
# #         padx=30,
# #         pady=25,
# #         highlightbackground=BORDER,
# #         highlightthickness=2
# #     )


# # # ---------- PLAYER SCREEN ----------

# # def player_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Welcome! 👋",
# #         font=("Arial", 27, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Enter your name to start the game",
# #         font=("Arial", 12),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=8)

# #     name_entry = tk.Entry(
# #         card,
# #         font=("Arial", 15),
# #         width=25,
# #         justify="center",
# #         relief="solid",
# #         bd=1,
# #         highlightbackground=BORDER,
# #         highlightcolor=PRIMARY,
# #         highlightthickness=1
# #     )

# #     name_entry.pack(pady=15)
# #     name_entry.focus()

# #     def submit_name():
# #         global player_name

# #         player_name = name_entry.get().strip()

# #         if not player_name:
# #             messagebox.showwarning(
# #                 "Name Required",
# #                 "Please enter your name."
# #             )
# #             return

# #         home_screen()

# #     create_button(
# #         card, "CONTINUE →", submit_name
# #     ).pack(pady=15)


# # # ---------- HOME SCREEN ----------

# # def home_screen():
# #     clear_screen()
# #     create_header()

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text=f"Hello, {player_name}!",
# #         font=("Arial", 24, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=12)

# #     tk.Label(
# #         card,
# #         text="Learn • Play • Stay Healthy",
# #         font=("Arial", 16),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text="Test your health knowledge with an exciting quiz!",
# #         font=("Arial", 11),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=10)

# #     tk.Label(
# #         card,
# #         text=f"🏆 High Score: {high_score_data['score']} "
# #              f"({high_score_data['name']})",
# #         font=("Arial", 13, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=8)

# #     create_button(
# #         card, "START QUIZ", category_screen
# #     ).pack(fill="x", pady=12)

# #     create_button(
# #         card, "EXIT", root.destroy
# #     ).pack(fill="x", pady=5)


# # # ---------- CATEGORY SCREEN ----------

# # def category_screen():
# #     clear_screen()
# #     create_header("SELECT CATEGORY")

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     tk.Label(
# #         card,
# #         text="Choose Your Topic",
# #         font=("Arial", 23, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=15)

# #     for category in quiz_data:
# #         create_button(
# #             card,
# #             category,
# #             lambda c=category: start_quiz(c)
# #         ).pack(fill="x", pady=7)

# #     create_button(
# #         card, "← BACK", home_screen
# #     ).pack(pady=12)


# # # ---------- START QUIZ ----------

# # def start_quiz(category):
# #     global selected_category, question_index, score

# #     selected_category = category
# #     question_index = 0
# #     score = 0

# #     show_question()


# # # ---------- SHOW QUESTION ----------

# # def show_question():
# #     global time_left, answer_locked

# #     clear_screen()
# #     create_header(selected_category.upper())

# #     questions = quiz_data[selected_category]
# #     total = len(questions)
# #     question = questions[question_index]

# #     answer_locked = False
# #     time_left = TIME_LIMIT

# #     # TOP SECTION
# #     top = tk.Frame(root, bg=BG)
# #     top.pack(fill="x", padx=35, pady=12)

# #     tk.Label(
# #         top,
# #         text=f"Question {question_index + 1} / {total}",
# #         font=("Arial", 14, "bold"),
# #         bg=BG,
# #         fg=DARK
# #     ).pack(anchor="w")

# #     # QUESTION PROGRESS
# #     style = ttk.Style()
# #     style.theme_use("clam")

# #     style.configure(
# #         "Blue.Horizontal.TProgressbar",
# #         troughcolor=LIGHT_BLUE,
# #         background=PRIMARY,
# #         thickness=12
# #     )

# #     progress = ttk.Progressbar(
# #         top,
# #         style="Blue.Horizontal.TProgressbar",
# #         length=500,
# #         maximum=total,
# #         value=question_index + 1
# #     )

# #     progress.pack(fill="x", pady=8)

# #     # TIMER DISPLAY
# #     timer_label = tk.Label(
# #         top,
# #         text=f"⏱ Time Left: {TIME_LIMIT} Seconds",
# #         font=("Arial", 16, "bold"),
# #         bg=BG,
# #         fg=PRIMARY
# #     )

# #     timer_label.pack(pady=5)

# #     timer_progress = ttk.Progressbar(
# #         top,
# #         style="Blue.Horizontal.TProgressbar",
# #         maximum=TIME_LIMIT,
# #         value=TIME_LIMIT
# #     )

# #     timer_progress.pack(fill="x", pady=4)

# #     # QUESTION CARD
# #     card = create_card(root)
# #     card.pack(
# #         fill="both",
# #         expand=True,
# #         padx=45,
# #         pady=10
# #     )

# #     tk.Label(
# #         card,
# #         text=question["question"],
# #         font=("Arial", 18, "bold"),
# #         bg=WHITE,
# #         fg=DARK,
# #         wraplength=650,
# #         justify="center"
# #     ).pack(pady=15)

# #     # ---------- ANSWER OPTIONS ----------

# #     option_frame = tk.Frame(
# #         card,
# #         bg=WHITE
# #     )

# #     option_frame.pack(
# #         fill="x",
# #         padx=20,
# #         pady=10
# #     )

# #     letters = ["A", "B", "C", "D"]

# #     for i, option in enumerate(question["options"]):

# #         btn = tk.Button(
# #             option_frame,
# #             text=f"{letters[i]}. {option}",
# #             font=("Arial", 13, "bold"),
# #             bg="#E3F2FD",
# #             fg="#1565C0",
# #             activebackground="#90CAF9",
# #             activeforeground=WHITE,
# #             relief="flat",
# #             cursor="hand2",
# #             anchor="w",
# #             padx=15,
# #             pady=10,
# #             bd=0,
# #             command=lambda ans=option: check_answer(ans)
# #         )

# #         btn.pack(
# #             fill="x",
# #             pady=5
# #         )

# #         btn.bind(
# #             "<Enter>",
# #             lambda e, b=btn: b.config(bg=LIGHT_BLUE)
# #         )

# #         btn.bind(
# #             "<Leave>",
# #             lambda e, b=btn: b.config(bg="#E3F2FD")
# #         )

# #     # START COUNTDOWN
# #     update_timer(timer_label, timer_progress)


# # # ---------- UPDATE TIMER ----------

# # def update_timer(timer_label, timer_progress):
# #     global time_left, timer_job

# #     if time_left <= 0:
# #         timer_job = None
# #         time_up()
# #         return

# #     timer_label.config(
# #         text=f"⏱ Time Left: {time_left} Seconds",
# #         fg=RED if time_left <= 10 else PRIMARY
# #     )

# #     timer_progress["value"] = time_left

# #     time_left -= 1

# #     timer_job = root.after(
# #         1000,
# #         lambda: update_timer(timer_label, timer_progress)
# #     )


# # # ---------- TIME UP ----------

# # def time_up():
# #     global answer_locked

# #     if answer_locked:
# #         return

# #     answer_locked = True
# #     cancel_timer()

# #     correct_answer = quiz_data[
# #         selected_category
# #     ][question_index]["answer"]

# #     messagebox.showwarning(
# #         "Time Up! ⏰",
# #         f"Sorry, time is over!\n"
# #         f"Correct answer: {correct_answer}"
# #     )

# #     next_question()


# # # ---------- CHECK ANSWER ----------

# # def check_answer(answer=None):
# #     global score, answer_locked

# #     if answer_locked:
# #         return

# #     if answer is None:
# #         return

# #     answer_locked = True
# #     cancel_timer()

# #     correct_answer = quiz_data[
# #         selected_category
# #     ][question_index]["answer"]

# #     if answer == correct_answer:

# #         score += 1

# #         messagebox.showinfo(
# #             "Result",
# #             "🎉 Correct Answer!"
# #         )

# #     else:

# #         messagebox.showinfo(
# #             "Result",
# #             f"❌ Incorrect Answer!\n"
# #             f"Correct Answer: {correct_answer}"
# #         )

# #     next_question()


# # # ---------- NEXT QUESTION ----------

# # def next_question():
# #     global question_index

# #     question_index += 1

# #     if question_index < len(quiz_data[selected_category]):
# #         show_question()

# #     else:
# #         result_screen()


# # # ---------- RESULT SCREEN ----------

# # def result_screen():
# #     global high_score_data

# #     clear_screen()
# #     create_header("QUIZ COMPLETED")

# #     total = len(quiz_data[selected_category])
# #     percentage = (score / total) * 100
# #     wrong = total - score

# #     new_record = score > high_score_data["score"]

# #     if new_record:
# #         high_score_data = {
# #             "score": score,
# #             "name": player_name
# #         }

# #         save_high_score(player_name, score)

# #     card = create_card(root)
# #     card.place(relx=0.5, rely=0.53, anchor="center")

# #     if percentage == 100:
# #         emoji = "🏆"
# #         message = "PERFECT SCORE!"

# #     elif percentage >= 80:
# #         emoji = "🎉"
# #         message = "EXCELLENT WORK!"

# #     elif percentage >= 50:
# #         emoji = "🌟"
# #         message = "GREAT JOB!"

# #     else:
# #         emoji = "💪"
# #         message = "KEEP PRACTICING!"

# #     tk.Label(
# #         card,
# #         text=emoji,
# #         font=("Segoe UI Emoji", 55),
# #         bg=WHITE
# #     ).pack(pady=3)

# #     tk.Label(
# #         card,
# #         text="GAME COMPLETED!",
# #         font=("Arial", 23, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=4)

# #     tk.Label(
# #         card,
# #         text=f"Congratulations, {player_name}!",
# #         font=("Arial", 15, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"Your Score: {score} / {total}",
# #         font=("Arial", 21, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=5)

# #     tk.Label(
# #         card,
# #         text=f"✅ Correct: {score}     ❌ Wrong: {wrong}",
# #         font=("Arial", 12, "bold"),
# #         bg=WHITE,
# #         fg=TEXT
# #     ).pack(pady=4)

# #     tk.Label(
# #         card,
# #         text=f"📊 Percentage: {percentage:.0f}%",
# #         font=("Arial", 13, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=4)

# #     tk.Label(
# #         card,
# #         text=message,
# #         font=("Arial", 17, "bold"),
# #         bg=WHITE,
# #         fg=PRIMARY
# #     ).pack(pady=5)

# #     if new_record:
# #         high_message = "🏆 NEW HIGH SCORE!"
# #     else:
# #         high_message = (
# #             f"🏆 High Score: {high_score_data['score']}"
# #         )

# #     tk.Label(
# #         card,
# #         text=high_message,
# #         font=("Arial", 12, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=4)

# #     tk.Label(
# #         card,
# #         text="🌈 Keep Learning • Keep Growing 🌈",
# #         font=("Arial", 11, "bold"),
# #         bg=WHITE,
# #         fg=DARK
# #     ).pack(pady=4)

# #     create_button(
# #         card, "🔄 PLAY AGAIN", category_screen
# #     ).pack(fill="x", pady=4)

# #     create_button(
# #         card, "🏠 HOME", home_screen
# #     ).pack(fill="x", pady=4)

# #     create_button(
# #         card, "🚪 EXIT", root.destroy
# #     ).pack(fill="x", pady=4)


# # # ---------- RUN PROGRAM ----------

# # player_screen()
# # root.mainloop()

# import tkinter as tk
# from tkinter import ttk, messagebox
# import json
# import os
# import random
# import html
# import webbrowser
# from datetime import datetime

# # ==========================================
# # HEALTH QUIZ GAME
# # Sky Blue & White Professional Edition
# # ==========================================

# BG = "#EFF6FF"
# DARK = "#1E3A8A"
# BLUE = "#2563EB"
# LIGHT_BLUE = "#DBEAFE"
# WHITE = "#FFFFFF"
# TEXT = "#1E293B"
# GREEN = "#16A34A"
# RED = "#DC2626"

# TIME_LIMIT = 30
# HIGH_FILE = "health_quiz_highscore.json"
# LEADER_FILE = "health_quiz_leaderboard.json"

# # ---------- SOUND EFFECTS ----------

# def play_sound(correct=True):
#     try:
#         import winsound
#         if correct:
#             winsound.MessageBeep(winsound.MB_ICONASTERISK)
#         else:
#             winsound.MessageBeep(winsound.MB_ICONHAND)
#     except Exception:
#         try:
#             root.bell()
#         except Exception:
#             pass


# # ---------- QUIZ QUESTIONS ----------

# raw_questions = {
#     "Nutrition": [
#         ("Which vitamin do we get from sunlight?",
#          ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
#          "Vitamin D", "Sunlight helps our skin produce Vitamin D."),
#         ("Which food is rich in protein?",
#          ["Rice", "Eggs", "Sugar", "Butter"],
#          "Eggs", "Eggs provide protein needed for growth and repair."),
#         ("Which mineral is important for bones?",
#          ["Iron", "Calcium", "Sodium", "Iodine"],
#          "Calcium helps maintain strong bones and teeth."),
#         ("Which fruit is rich in Vitamin C?",
#          ["Orange", "Banana", "Apple", "Grapes"],
#          "Orange", "Oranges are a good source of Vitamin C."),
#         ("Which is a healthy drink?",
#          ["Soft Drink", "Water", "Soda", "Energy Drink"],
#          "Water", "Water supports hydration and normal body functions."),
#         ("Which food gives us energy?",
#          ["Rice", "Water", "Salt", "Minerals"],
#          "Rice", "Rice contains carbohydrates, an important energy source."),
#         ("Which vegetable is rich in Vitamin A?",
#          ["Carrot", "Potato", "Onion", "Cucumber"],
#          "Carrot", "Carrots contain beta-carotene, which the body converts to Vitamin A."),
#         ("Which nutrient helps build muscles?",
#          ["Protein", "Sugar", "Salt", "Water"],
#          "Protein", "Protein supports muscle growth and tissue repair."),
#         ("Which of these is a whole grain?",
#          ["Oats", "Candy", "Chocolate", "Soda"],
#          "Oats", "Oats are a whole grain that provides fibre."),
#         ("Which food is a good source of calcium?",
#          ["Milk", "Chips", "Candy", "Cola"],
#          "Milk", "Milk provides calcium for bones and teeth.")
#     ],
#     "Fitness": [
#         ("Which activity improves fitness?",
#          ["Walking", "Sitting", "Watching TV", "Sleeping"],
#          "Walking", "Walking is a simple form of physical activity."),
#         ("Which exercise improves flexibility?",
#          ["Yoga", "Gaming", "Sleeping", "Reading"],
#          "Yoga", "Yoga includes movements that can improve flexibility."),
#         ("How many minutes of moderate exercise are recommended weekly for adults?",
#          ["30", "60", "150", "500"],
#          "150", "Adults are generally advised to do at least 150 minutes of moderate activity weekly."),
#         ("Which organ pumps blood?",
#          ["Lungs", "Heart", "Brain", "Stomach"],
#          "Heart", "The heart pumps blood around the body."),
#         ("What should you do before exercise?",
#          ["Warm up", "Sleep", "Eat too much", "Nothing"],
#          "Warm up", "A warm-up prepares the body for physical activity."),
#         ("Which activity improves heart health?",
#          ["Cycling", "Sitting", "Gaming", "Watching TV"],
#          "Cycling", "Cycling is an aerobic activity that supports cardiovascular fitness."),
#         ("Which exercise helps improve balance?",
#          ["Standing on one leg", "Sleeping", "Reading", "Eating"],
#          "Standing on one leg", "This activity practices balance and body control."),
#         ("Why is stretching useful?",
#          ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
#          "Improves flexibility", "Stretching can help maintain range of motion."),
#         ("Which is a good daily habit?",
#          ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
#          "Regular movement", "Regular movement supports general health."),
#         ("What should you do after exercise?",
#          ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
#          "Cool down", "A cool-down helps the body gradually return to rest.")
#     ],
#     "Mental Health": [
#         ("Which activity can help reduce stress?",
#          ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
#          "Meditation", "Meditation can encourage relaxation and focus."),
#         ("Which is important for mental health?",
#          ["Good sleep", "No rest", "Isolation", "Excessive stress"],
#          "Good sleep", "Adequate sleep supports emotional and mental wellbeing."),
#         ("Who can you talk to when feeling stressed?",
#          ["Trusted person", "Nobody", "No one", "Stranger online"],
#          "Trusted person", "Talking to someone trusted can help you find support."),
#         ("Which activity helps you relax?",
#          ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
#          "Deep breathing", "Slow breathing can help the body relax."),
#         ("What is a healthy way to manage emotions?",
#          ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
#          "Talk about feelings", "Sharing feelings with someone trusted can help."),
#         ("Which habit supports mental wellness?",
#          ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
#          "Regular sleep", "A consistent sleep routine supports wellbeing."),
#         ("What can improve your mood?",
#          ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
#          "Enjoyable activities", "Positive activities can support emotional wellbeing."),
#         ("What does mindfulness mean?",
#          ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
#          "Being present", "Mindfulness means paying attention to the present moment."),
#         ("Which is a healthy way to handle a problem?",
#          ["Ask for support", "Hide every problem", "Panic", "Give up"],
#          "Ask for support", "Trusted people can help us think through difficulties."),
#         ("Which activity can help you feel calm?",
#          ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
#          "Listening to relaxing music", "Relaxing music may help some people unwind.")
#     ],
#     "Disease Prevention": [
#         ("What should you do before eating?",
#          ["Wash hands", "Touch face", "Skip washing", "Nothing"],
#          "Wash hands", "Handwashing with soap helps remove germs."),
#         ("Which habit helps prevent tooth decay?",
#          ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
#          "Brush teeth", "Brushing regularly helps remove plaque."),
#         ("What protects us from many infectious diseases?",
#          ["Vaccination", "Junk food", "No sleep", "Skipping water"],
#          "Vaccination", "Vaccines train the immune system to recognize certain infections."),
#         ("Which is a safe drinking water practice?",
#          ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
#          "Drink clean water", "Clean drinking water reduces the risk of waterborne illness."),
#         ("What should you do when you cough or sneeze?",
#          ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
#          "Cover mouth and nose", "Covering coughs and sneezes helps reduce germ spread."),
#         ("How can you help prevent mosquito bites?",
#          ["Use mosquito nets", "Keep standing water", "Ignore mosquitoes", "Avoid screens"],
#          "Use mosquito nets", "Mosquito nets help prevent mosquito bites during sleep."),
#         ("Which habit supports good hygiene?",
#          ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
#          "Regular bathing", "Regular personal hygiene helps keep the body clean."),
#         ("Why should food be stored properly?",
#          ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
#          "To prevent contamination", "Proper storage helps prevent food contamination."),
#         ("Which action helps prevent the spread of germs?",
#          ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
#          "Wash hands with soap", "Soap and water help remove germs from hands."),
#         ("Who should you consult when you are unwell?",
#          ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
#          "Healthcare professional", "A qualified healthcare professional can provide appropriate advice.")
#     ]
# }

# # Difficulty: first 4 Easy, next 3 Medium, last 3 Hard
# quiz_data = {}

# for category, questions in raw_questions.items():
#     quiz_data[category] = []

#     for i, item in enumerate(questions):
#         if i < 4:
#             level = "Easy"
#         elif i < 7:
#             level = "Medium"
#         else:
#             level = "Hard"

#         quiz_data[category].append({
#             "question": item[0],
#             "options": item[1],
#             "answer": item[2],
#             "explanation": item[3],
#             "difficulty": level
#         })


# # ---------- FILE FUNCTIONS ----------

# def read_json(path, default):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             return json.load(f)
#     except (OSError, ValueError):
#         return default


# def write_json(path, data):
#     try:
#         with open(path, "w", encoding="utf-8") as f:
#             json.dump(data, f, indent=4, ensure_ascii=False)
#     except OSError:
#         messagebox.showwarning("Save Error", "Could not save data.")


# high_data = read_json(HIGH_FILE, {"score": 0, "name": "None"})
# leaderboard = read_json(LEADER_FILE, [])


# # ---------- MAIN WINDOW ----------

# root = tk.Tk()
# root.title("Health Quiz Game")
# root.geometry("900x700")
# root.minsize(720, 600)
# root.configure(bg=BG)

# player_name = ""
# selected_category = ""
# selected_difficulty = "All"
# questions = []
# question_index = 0
# score = 0
# time_left = TIME_LIMIT
# timer_job = None
# answer_locked = False
# category_scores = {}
# category_totals = {}


# # ---------- COMMON FUNCTIONS ----------

# def stop_timer():
#     global timer_job
#     if timer_job is not None:
#         try:
#             root.after_cancel(timer_job)
#         except tk.TclError:
#             pass
#         timer_job = None


# def clear_screen():
#     stop_timer()
#     for widget in root.winfo_children():
#         widget.destroy()


# def header(title="HEALTH QUIZ GAME"):
#     bar = tk.Frame(root, bg=DARK, height=70)
#     bar.pack(fill="x")
#     bar.pack_propagate(False)

#     tk.Label(
#         bar, text="♥  " + title + "  ♥",
#         font=("Arial", 21, "bold"),
#         bg=DARK, fg=WHITE
#     ).pack(expand=True)


# def card(parent):
#     return tk.Frame(
#         parent, bg=WHITE, padx=25, pady=20,
#         highlightbackground="#93C5FD",
#         highlightthickness=2
#     )


# def make_button(parent, text, command, color=BLUE):
#     b = tk.Button(
#         parent, text=text, command=command,
#         font=("Arial", 12, "bold"),
#         bg=color, fg=WHITE,
#         activebackground=DARK,
#         activeforeground=WHITE,
#         relief="flat", cursor="hand2",
#         padx=15, pady=10, bd=0
#     )
#     return b


# def animate_label(label, text, index=0):
#     if not label.winfo_exists():
#         return

#     label.config(text=text[:index])

#     if index < len(text):
#         root.after(
#             65,
#             lambda: animate_label(label, text, index + 1)
#         )


# # ---------- WELCOME SCREEN ----------

# def welcome_screen():
#     clear_screen()
#     header()

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     title = tk.Label(
#         panel, text="",
#         font=("Arial", 27, "bold"),
#         bg=WHITE, fg=BLUE
#     )
#     title.pack(pady=15)

#     animate_label(title, "Welcome to Health Quiz! ✨")

#     tk.Label(
#         panel,
#         text="Learn • Play • Stay Healthy",
#         font=("Arial", 16, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     tk.Label(
#         panel,
#         text="Test your knowledge and earn your certificate!",
#         font=("Arial", 11),
#         bg=WHITE, fg=TEXT
#     ).pack(pady=10)

#     name_entry = tk.Entry(
#         panel, font=("Arial", 15),
#         justify="center", width=25
#     )
#     name_entry.pack(pady=15)
#     name_entry.insert(0, "")

#     tk.Label(
#         panel, text="Enter Your Name",
#         bg=WHITE, fg=TEXT,
#         font=("Arial", 11)
#     ).pack()

#     def continue_game():
#         global player_name
#         player_name = name_entry.get().strip()

#         if not player_name:
#             messagebox.showwarning(
#                 "Name Required", "Please enter your name."
#             )
#             return

#         home_screen()

#     make_button(
#         panel, "START GAME →", continue_game
#     ).pack(fill="x", pady=12)

#     make_button(
#         panel, "🏆 LEADERBOARD", show_leaderboard
#     ).pack(fill="x", pady=5)


# # ---------- HOME SCREEN ----------

# def home_screen():
#     clear_screen()
#     header()

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text=f"Hello, {player_name}! 👋",
#         font=("Arial", 24, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     tk.Label(
#         panel, text="Your Health Knowledge Adventure",
#         font=("Arial", 13),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=8)

#     tk.Label(
#         panel,
#         text=f"🏆 Best Score: {high_data.get('score', 0)}",
#         font=("Arial", 13, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=8)

#     make_button(
#         panel, "🎯 START QUIZ", category_screen
#     ).pack(fill="x", pady=7)

#     make_button(
#         panel, "🏆 LEADERBOARD", show_leaderboard
#     ).pack(fill="x", pady=7)

#     make_button(
#         panel, "EXIT", root.destroy
#     ).pack(fill="x", pady=7)


# # ---------- CATEGORY SCREEN ----------

# def category_screen():
#     clear_screen()
#     header("SELECT CATEGORY")

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text="Choose Your Category",
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=12)

#     for category in quiz_data:
#         make_button(
#             panel, category,
#             lambda c=category: difficulty_screen(c)
#         ).pack(fill="x", pady=5)

#     make_button(
#         panel, "← HOME", home_screen
#     ).pack(fill="x", pady=10)


# # ---------- DIFFICULTY SCREEN ----------

# def difficulty_screen(category):
#     clear_screen()
#     header("SELECT DIFFICULTY")

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text=category,
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=12)

#     tk.Label(
#         panel, text="Choose Your Level",
#         font=("Arial", 13),
#         bg=WHITE, fg=TEXT
#     ).pack(pady=8)

#     levels = [
#         ("Easy 🟢", "Easy"),
#         ("Medium 🟡", "Medium"),
#         ("Hard 🔴", "Hard"),
#         ("All Levels ⭐", "All")
#     ]

#     for label, level in levels:
#         make_button(
#             panel, label,
#             lambda l=level, c=category: start_quiz(c, l)
#         ).pack(fill="x", pady=6)

#     make_button(
#         panel, "← BACK",
#         category_screen
#     ).pack(fill="x", pady=8)


# # ---------- START QUIZ ----------

# def start_quiz(category, difficulty):
#     global selected_category, selected_difficulty
#     global questions, question_index, score
#     global category_scores, category_totals

#     selected_category = category
#     selected_difficulty = difficulty

#     questions = [
#         q for q in quiz_data[category]
#         if difficulty == "All" or q["difficulty"] == difficulty
#     ]

#     random.shuffle(questions)

#     question_index = 0
#     score = 0
#     category_scores = {category: 0}
#     category_totals = {category: len(questions)}

#     show_question()


# # ---------- SHOW QUESTION ----------

# def show_question():
#     global answer_locked, time_left

#     clear_screen()
#     header(selected_category.upper())

#     answer_locked = False
#     time_left = TIME_LIMIT

#     question = questions[question_index]
#     total = len(questions)

#     top = tk.Frame(root, bg=BG)
#     top.pack(fill="x", padx=35, pady=10)

#     tk.Label(
#         top,
#         text=f"Question {question_index + 1} / {total}   |   {selected_difficulty}",
#         font=("Arial", 13, "bold"),
#         bg=BG, fg=DARK
#     ).pack(anchor="w")

#     progress_style = ttk.Style()
#     progress_style.theme_use("clam")
#     progress_style.configure(
#         "Blue.Horizontal.TProgressbar",
#         troughcolor=LIGHT_BLUE,
#         background=BLUE,
#         thickness=12
#     )

#     progress = ttk.Progressbar(
#         top, maximum=total,
#         value=question_index + 1,
#         style="Blue.Horizontal.TProgressbar"
#     )
#     progress.pack(fill="x", pady=7)

#     timer_label = tk.Label(
#         top,
#         text=f"⏱ Time Left: {TIME_LIMIT}",
#         font=("Arial", 15, "bold"),
#         bg=BG, fg=BLUE
#     )
#     timer_label.pack(pady=3)

#     timer_bar = ttk.Progressbar(
#         top, maximum=TIME_LIMIT,
#         value=TIME_LIMIT,
#         style="Blue.Horizontal.TProgressbar"
#     )
#     timer_bar.pack(fill="x")

#     panel = card(root)
#     panel.pack(fill="both", expand=True, padx=35, pady=10)

#     tk.Label(
#         panel, text=question["question"],
#         font=("Arial", 17, "bold"),
#         bg=WHITE, fg=DARK,
#         wraplength=700,
#         justify="center"
#     ).pack(pady=15)

#     options_frame = tk.Frame(panel, bg=WHITE)
#     options_frame.pack(fill="x", padx=20, pady=10)

#     letters = ["A", "B", "C", "D"]

#     for i, option in enumerate(question["options"]):
#         b = tk.Button(
#             options_frame,
#             text=f"{letters[i]}. {option}",
#             font=("Arial", 13, "bold"),
#             bg=LIGHT_BLUE,
#             fg=DARK,
#             activebackground="#93C5FD",
#             activeforeground=DARK,
#             relief="flat",
#             anchor="w",
#             padx=15, pady=11,
#             cursor="hand2",
#             command=lambda a=option: check_answer(a)
#         )
#         b.pack(fill="x", pady=5)

#     make_button(
#         panel, "🏠 QUIT QUIZ",
#         confirm_quit, color=DARK
#     ).pack(pady=8)

#     update_timer(timer_label, timer_bar)


# # ---------- TIMER ----------

# def update_timer(label, bar):
#     global time_left, timer_job

#     if time_left <= 0:
#         timer_job = None
#         time_up()
#         return

#     label.config(
#         text=f"⏱ Time Left: {time_left} Seconds",
#         fg=RED if time_left <= 10 else BLUE
#     )
#     bar["value"] = time_left

#     time_left -= 1
#     timer_job = root.after(
#         1000,
#         lambda: update_timer(label, bar)
#     )


# def time_up():
#     global answer_locked

#     if answer_locked:
#         return

#     answer_locked = True
#     play_sound(False)

#     q = questions[question_index]

#     messagebox.showwarning(
#         "Time Up! ⏰",
#         f"Correct Answer: {q['answer']}\n\n"
#         f"Explanation: {q['explanation']}"
#     )

#     next_question()


# # ---------- ANSWER CHECK ----------

# def check_answer(answer):
#     global score, answer_locked

#     if answer_locked:
#         return

#     answer_locked = True
#     stop_timer()

#     q = questions[question_index]
#     correct = q["answer"]

#     if answer == correct:
#         score += 1
#         category_scores[selected_category] += 1
#         play_sound(True)

#         messagebox.showinfo(
#             "Correct! 🎉",
#             "Excellent! Correct Answer!\n\n"
#             f"📚 Explanation:\n{q['explanation']}"
#         )
#     else:
#         play_sound(False)

#         messagebox.showinfo(
#             "Wrong Answer ❌",
#             f"Your Answer: {answer}\n"
#             f"Correct Answer: {correct}\n\n"
#             f"📚 Explanation:\n{q['explanation']}"
#         )

#     next_question()


# # ---------- NEXT QUESTION ----------

# def next_question():
#     global question_index

#     question_index += 1

#     if question_index < len(questions):
#         show_question()
#     else:
#         result_screen()


# def confirm_quit():
#     if messagebox.askyesno(
#         "Quit Quiz",
#         "Are you sure you want to leave this quiz?"
#     ):
#         home_screen()


# # ---------- SAVE LEADERBOARD ----------

# def save_result():
#     global high_data, leaderboard

#     entry = {
#         "name": player_name,
#         "score": score,
#         "total": len(questions),
#         "category": selected_category,
#         "difficulty": selected_difficulty,
#         "date": datetime.now().strftime("%d-%m-%Y")
#     }

#     leaderboard.append(entry)

#     leaderboard.sort(
#         key=lambda x: (
#             x.get("score", 0),
#             x.get("total", 1)
#         ),
#         reverse=True
#     )

#     leaderboard = leaderboard[:10]
#     write_json(LEADER_FILE, leaderboard)

#     if score > high_data.get("score", 0):
#         high_data = {
#             "score": score,
#             "name": player_name
#         }
#         write_json(HIGH_FILE, high_data)


# # ---------- LEADERBOARD ----------

# def show_leaderboard():
#     clear_screen()
#     header("🏆 LEADERBOARD")

#     panel = card(root)
#     panel.pack(fill="both", expand=True, padx=30, pady=25)

#     tk.Label(
#         panel, text="TOP 10 PLAYERS",
#         font=("Arial", 20, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     data = read_json(LEADER_FILE, [])

#     table_frame = tk.Frame(panel, bg=WHITE)
#     table_frame.pack(fill="both", expand=True)

#     columns = ("Rank", "Name", "Score", "Category", "Level")

#     tree = ttk.Treeview(
#         table_frame,
#         columns=columns,
#         show="headings",
#         height=10
#     )

#     for col in columns:
#         tree.heading(col, text=col)
#         tree.column(col, width=120, anchor="center")

#     tree.pack(fill="both", expand=True)

#     for i, item in enumerate(data[:10], 1):
#         tree.insert(
#             "", "end",
#             values=(
#                 i,
#                 item.get("name", ""),
#                 f"{item.get('score', 0)}/{item.get('total', 0)}",
#                 item.get("category", ""),
#                 item.get("difficulty", "")
#             )
#         )

#     if not data:
#         tk.Label(
#             panel, text="No scores yet. Play your first quiz!",
#             bg=WHITE, fg=TEXT
#         ).pack(pady=10)

#     make_button(
#         panel, "← HOME", home_screen
#     ).pack(pady=10)


# # ---------- CATEGORY-WISE SCORE ----------

# def show_category_scores(parent):
#     tk.Label(
#         parent, text="📊 CATEGORY-WISE SCORE",
#         font=("Arial", 14, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=8)

#     for category, points in category_scores.items():
#         total = category_totals.get(category, 0)

#         tk.Label(
#             parent,
#             text=f"{category}: {points} / {total}",
#             font=("Arial", 11, "bold"),
#             bg=WHITE, fg=BLUE
#         ).pack(pady=3)


# # ---------- CERTIFICATE ----------

# def create_certificate():
#     total = len(questions)
#     percent = round(score / total * 100)

#     filename = "Health_Quiz_Certificate_" + "".join(
#         c if c.isalnum() else "_" for c in player_name
#     ) + ".html"

#     certificate = f"""
# <!DOCTYPE html>
# <html>
# <head>
# <meta charset="UTF-8">
# <title>Health Quiz Certificate</title>
# <style>
# body {{
#     background: #eff6ff;
#     font-family: Arial, sans-serif;
#     text-align: center;
#     padding: 35px;
# }}
# .certificate {{
#     background: white;
#     border: 12px double #2563eb;
#     padding: 45px 20px;
#     max-width: 850px;
#     margin: auto;
# }}
# h1 {{ color: #1e3a8a; font-size: 38px; }}
# h2 {{ color: #2563eb; }}
# .name {{ font-size: 34px; color: #1d4ed8; }}
# p {{ font-size: 18px; color: #334155; }}
# .footer {{ margin-top: 50px; }}
# @media print {{
#     body {{ background: white; padding: 0; }}
#     .certificate {{ border: 12px double #2563eb; }}
#     button {{ display: none; }}
# }}
# </style>
# </head>
# <body>
# <div class="certificate">
# <h1>🏆 CERTIFICATE OF ACHIEVEMENT</h1>
# <h2>HEALTH QUIZ GAME</h2>
# <p>This certificate is proudly presented to</p>
# <div class="name">{html.escape(player_name)}</div>
# <p>For successfully completing the Health Quiz.</p>
# <p><b>Category:</b> {html.escape(selected_category)}</p>
# <p><b>Difficulty:</b> {html.escape(selected_difficulty)}</p>
# <p><b>Score:</b> {score} / {total}</p>
# <p><b>Percentage:</b> {percent}%</p>
# <p><b>Date:</b> {datetime.now().strftime("%d-%m-%Y")}</p>
# <div class="footer">
# <h2>Keep Learning • Keep Growing!</h2>
# <p>Health Quiz Game</p>
# </div>
# </div>
# <button onclick="window.print()">Print / Save as PDF</button>
# </body>
# </html>
# """

#     try:
#         with open(filename, "w", encoding="utf-8") as f:
#             f.write(certificate)

#         webbrowser.open(
#             "file://" + os.path.abspath(filename)
#         )

#         messagebox.showinfo(
#             "Certificate Created 🎓",
#             f"Certificate saved as:\n{filename}\n\n"
#             "Use Print → Save as PDF in your browser."
#         )
#     except OSError as error:
#         messagebox.showerror(
#             "Certificate Error",
#             str(error)
#         )


# # ---------- RESULT SCREEN ----------

# def result_screen():
#     clear_screen()
#     save_result()

#     total = len(questions)
#     percentage = round((score / total) * 100)

#     header("QUIZ COMPLETED")

#     panel = card(root)
#     panel.pack(
#         fill="both",
#         expand=True,
#         padx=35,
#         pady=15
#     )

#     if percentage == 100:
#         emoji = "🏆"
#         message = "PERFECT SCORE!"
#     elif percentage >= 80:
#         emoji = "🎉"
#         message = "EXCELLENT WORK!"
#     elif percentage >= 50:
#         emoji = "🌟"
#         message = "GREAT JOB!"
#     else:
#         emoji = "💪"
#         message = "KEEP PRACTICING!"

#     tk.Label(
#         panel, text=emoji,
#         font=("Segoe UI Emoji", 40),
#         bg=WHITE
#     ).pack(pady=3)

#     tk.Label(
#         panel, text=message,
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=5)

#     tk.Label(
#         panel,
#         text=f"Congratulations, {player_name}!",
#         font=("Arial", 14, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"Your Score: {score} / {total}",
#         font=("Arial", 19, "bold"),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"📊 Percentage: {percentage}%",
#         font=("Arial", 13, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"🏆 Best Score: {high_data.get('score', 0)}",
#         font=("Arial", 12, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     show_category_scores(panel)

#     make_button(
#         panel, "🎓 GET CERTIFICATE",
#         create_certificate
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🏆 VIEW LEADERBOARD",
#         show_leaderboard
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🔄 PLAY AGAIN",
#         category_screen
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🏠 HOME",
#         home_screen
#     ).pack(fill="x", pady=5)


# # ---------- START PROGRAM ----------


# BG = "#EFF6FF"
# DARK = "#1E3A8A"
# BLUE = "#2563EB"
# LIGHT_BLUE = "#DBEAFE"
# WHITE = "#FFFFFF"
# TEXT = "#1E293B"
# GREEN = "#16A34A"
# RED = "#DC2626"

# TIME_LIMIT = 30
# HIGH_FILE = "health_quiz_highscore.json"
# LEADER_FILE = "health_quiz_leaderboard.json"

# # ---------- SOUND EFFECTS ----------

# def play_sound(correct=True):
#     try:
#         import winsound
#         if correct:
#             winsound.MessageBeep(winsound.MB_ICONASTERISK)
#         else:
#             winsound.MessageBeep(winsound.MB_ICONHAND)
#     except Exception:
#         try:
#             root.bell()
#         except Exception:
#             pass


# # ---------- QUIZ QUESTIONS ----------

# raw_questions = {
#     "Nutrition": [
#         ("Which vitamin do we get from sunlight?",
#          ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
#          "Vitamin D", "Sunlight helps our skin produce Vitamin D."),
#         ("Which food is rich in protein?",
#          ["Rice", "Eggs", "Sugar", "Butter"],
#          "Eggs", "Eggs provide protein needed for growth and repair."),
#         ("Which mineral is important for bones?",
#          ["Iron", "Calcium", "Sodium", "Iodine"],
#          "Calcium helps maintain strong bones and teeth."),
#         ("Which fruit is rich in Vitamin C?",
#          ["Orange", "Banana", "Apple", "Grapes"],
#          "Orange", "Oranges are a good source of Vitamin C."),
#         ("Which is a healthy drink?",
#          ["Soft Drink", "Water", "Soda", "Energy Drink"],
#          "Water", "Water supports hydration and normal body functions."),
#         ("Which food gives us energy?",
#          ["Rice", "Water", "Salt", "Minerals"],
#          "Rice", "Rice contains carbohydrates, an important energy source."),
#         ("Which vegetable is rich in Vitamin A?",
#          ["Carrot", "Potato", "Onion", "Cucumber"],
#          "Carrot", "Carrots contain beta-carotene, which the body converts to Vitamin A."),
#         ("Which nutrient helps build muscles?",
#          ["Protein", "Sugar", "Salt", "Water"],
#          "Protein", "Protein supports muscle growth and tissue repair."),
#         ("Which of these is a whole grain?",
#          ["Oats", "Candy", "Chocolate", "Soda"],
#          "Oats", "Oats are a whole grain that provides fibre."),
#         ("Which food is a good source of calcium?",
#          ["Milk", "Chips", "Candy", "Cola"],
#          "Milk", "Milk provides calcium for bones and teeth.")
#     ],
#     "Fitness": [
#         ("Which activity improves fitness?",
#          ["Walking", "Sitting", "Watching TV", "Sleeping"],
#          "Walking", "Walking is a simple form of physical activity."),
#         ("Which exercise improves flexibility?",
#          ["Yoga", "Gaming", "Sleeping", "Reading"],
#          "Yoga", "Yoga includes movements that can improve flexibility."),
#         ("How many minutes of moderate exercise are recommended weekly for adults?",
#          ["30", "60", "150", "500"],
#          "150", "Adults are generally advised to do at least 150 minutes of moderate activity weekly."),
#         ("Which organ pumps blood?",
#          ["Lungs", "Heart", "Brain", "Stomach"],
#          "Heart", "The heart pumps blood around the body."),
#         ("What should you do before exercise?",
#          ["Warm up", "Sleep", "Eat too much", "Nothing"],
#          "Warm up", "A warm-up prepares the body for physical activity."),
#         ("Which activity improves heart health?",
#          ["Cycling", "Sitting", "Gaming", "Watching TV"],
#          "Cycling", "Cycling is an aerobic activity that supports cardiovascular fitness."),
#         ("Which exercise helps improve balance?",
#          ["Standing on one leg", "Sleeping", "Reading", "Eating"],
#          "Standing on one leg", "This activity practices balance and body control."),
#         ("Why is stretching useful?",
#          ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
#          "Improves flexibility", "Stretching can help maintain range of motion."),
#         ("Which is a good daily habit?",
#          ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
#          "Regular movement", "Regular movement supports general health."),
#         ("What should you do after exercise?",
#          ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
#          "Cool down", "A cool-down helps the body gradually return to rest.")
#     ],
#     "Mental Health": [
#         ("Which activity can help reduce stress?",
#          ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
#          "Meditation", "Meditation can encourage relaxation and focus."),
#         ("Which is important for mental health?",
#          ["Good sleep", "No rest", "Isolation", "Excessive stress"],
#          "Good sleep", "Adequate sleep supports emotional and mental wellbeing."),
#         ("Who can you talk to when feeling stressed?",
#          ["Trusted person", "Nobody", "No one", "Stranger online"],
#          "Trusted person", "Talking to someone trusted can help you find support."),
#         ("Which activity helps you relax?",
#          ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
#          "Deep breathing", "Slow breathing can help the body relax."),
#         ("What is a healthy way to manage emotions?",
#          ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
#          "Talk about feelings", "Sharing feelings with someone trusted can help."),
#         ("Which habit supports mental wellness?",
#          ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
#          "Regular sleep", "A consistent sleep routine supports wellbeing."),
#         ("What can improve your mood?",
#          ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
#          "Enjoyable activities", "Positive activities can support emotional wellbeing."),
#         ("What does mindfulness mean?",
#          ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
#          "Being present", "Mindfulness means paying attention to the present moment."),
#         ("Which is a healthy way to handle a problem?",
#          ["Ask for support", "Hide every problem", "Panic", "Give up"],
#          "Ask for support", "Trusted people can help us think through difficulties."),
#         ("Which activity can help you feel calm?",
#          ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
#          "Listening to relaxing music", "Relaxing music may help some people unwind.")
#     ],
#     "Disease Prevention": [
#         ("What should you do before eating?",
#          ["Wash hands", "Touch face", "Skip washing", "Nothing"],
#          "Wash hands", "Handwashing with soap helps remove germs."),
#         ("Which habit helps prevent tooth decay?",
#          ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
#          "Brush teeth", "Brushing regularly helps remove plaque."),
#         ("What protects us from many infectious diseases?",
#          ["Vaccination", "Junk food", "No sleep", "Skipping water"],
#          "Vaccination", "Vaccines train the immune system to recognize certain infections."),
#         ("Which is a safe drinking water practice?",
#          ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
#          "Drink clean water", "Clean drinking water reduces the risk of waterborne illness."),
#         ("What should you do when you cough or sneeze?",
#          ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
#          "Cover mouth and nose", "Covering coughs and sneezes helps reduce germ spread."),
#         ("How can you help prevent mosquito bites?",
#          ["Use mosquito nets", "Keep standing water", "Ignore mosquitoes", "Avoid screens"],
#          "Use mosquito nets", "Mosquito nets help prevent mosquito bites during sleep."),
#         ("Which habit supports good hygiene?",
#          ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
#          "Regular bathing", "Regular personal hygiene helps keep the body clean."),
#         ("Why should food be stored properly?",
#          ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
#          "To prevent contamination", "Proper storage helps prevent food contamination."),
#         ("Which action helps prevent the spread of germs?",
#          ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
#          "Wash hands with soap", "Soap and water help remove germs from hands."),
#         ("Who should you consult when you are unwell?",
#          ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
#          "Healthcare professional", "A qualified healthcare professional can provide appropriate advice.")
#     ]
# }

# # Difficulty: first 4 Easy, next 3 Medium, last 3 Hard
# quiz_data = {}

# for category, questions in raw_questions.items():
#     quiz_data[category] = []

#     for i, item in enumerate(questions):
#         if i < 4:
#             level = "Easy"
#         elif i < 7:
#             level = "Medium"
#         else:
#             level = "Hard"

#         quiz_data[category].append({
#             "question": item[0],
#             "options": item[1],
#             "answer": item[2],
#             "explanation": item[3] if len(item) > 3 else "No explanation available.",
#             "difficulty": level
#         })


# # ---------- FILE FUNCTIONS ----------

# def read_json(path, default):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             return json.load(f)
#     except (OSError, ValueError):
#         return default


# def write_json(path, data):
#     try:
#         with open(path, "w", encoding="utf-8") as f:
#             json.dump(data, f, indent=4, ensure_ascii=False)
#     except OSError:
#         messagebox.showwarning("Save Error", "Could not save data.")


# high_data = read_json(HIGH_FILE, {"score": 0, "name": "None"})
# leaderboard = read_json(LEADER_FILE, [])


# # ---------- MAIN WINDOW ----------

# root = tk.Tk()
# root.title("Health Quiz Game")
# root.geometry("900x700")
# root.minsize(720, 600)
# root.configure(bg=BG)

# player_name = ""
# selected_category = ""
# selected_difficulty = "All"
# questions = []
# question_index = 0
# score = 0
# time_left = TIME_LIMIT
# timer_job = None
# answer_locked = False
# category_scores = {}
# category_totals = {}


# # ---------- COMMON FUNCTIONS ----------

# def stop_timer():
#     global timer_job
#     if timer_job is not None:
#         try:
#             root.after_cancel(timer_job)
#         except tk.TclError:
#             pass
#         timer_job = None


# def clear_screen():
#     stop_timer()
#     for widget in root.winfo_children():
#         widget.destroy()


# def header(title="HEALTH QUIZ GAME"):
#     bar = tk.Frame(root, bg=DARK, height=70)
#     bar.pack(fill="x")
#     bar.pack_propagate(False)

#     tk.Label(
#         bar, text="♥  " + title + "  ♥",
#         font=("Arial", 21, "bold"),
#         bg=DARK, fg=WHITE
#     ).pack(expand=True)


# def card(parent):
#     return tk.Frame(
#         parent, bg=WHITE, padx=25, pady=20,
#         highlightbackground="#93C5FD",
#         highlightthickness=2
#     )


# def make_button(parent, text, command, color=BLUE):
#     b = tk.Button(
#         parent, text=text, command=command,
#         font=("Arial", 12, "bold"),
#         bg=color, fg=WHITE,
#         activebackground=DARK,
#         activeforeground=WHITE,
#         relief="flat", cursor="hand2",
#         padx=15, pady=10, bd=0
#     )
#     return b


# def animate_label(label, text, index=0):
#     if not label.winfo_exists():
#         return

#     label.config(text=text[:index])

#     if index < len(text):
#         root.after(
#             65,
#             lambda: animate_label(label, text, index + 1)
#         )


# # ---------- WELCOME SCREEN ----------

# def welcome_screen():
#     clear_screen()
#     header()

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     title = tk.Label(
#         panel, text="",
#         font=("Arial", 27, "bold"),
#         bg=WHITE, fg=BLUE
#     )
#     title.pack(pady=15)

#     animate_label(title, "Welcome to Health Quiz! ✨")

#     tk.Label(
#         panel,
#         text="Learn • Play • Stay Healthy",
#         font=("Arial", 16, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     tk.Label(
#         panel,
#         text="Test your knowledge and earn your certificate!",
#         font=("Arial", 11),
#         bg=WHITE, fg=TEXT
#     ).pack(pady=10)

#     name_entry = tk.Entry(
#         panel, font=("Arial", 15),
#         justify="center", width=25
#     )
#     name_entry.pack(pady=15)
#     name_entry.insert(0, "")

#     tk.Label(
#         panel, text="Enter Your Name",
#         bg=WHITE, fg=TEXT,
#         font=("Arial", 11)
#     ).pack()

#     def continue_game():
#         global player_name
#         player_name = name_entry.get().strip()

#         if not player_name:
#             messagebox.showwarning(
#                 "Name Required", "Please enter your name."
#             )
#             return

#         home_screen()

#     make_button(
#         panel, "START GAME →", continue_game
#     ).pack(fill="x", pady=12)

#     make_button(
#         panel, "🏆 LEADERBOARD", show_leaderboard
#     ).pack(fill="x", pady=5)


# # ---------- HOME SCREEN ----------

# def home_screen():
#     clear_screen()
#     header()

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text=f"Hello, {player_name}! 👋",
#         font=("Arial", 24, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     tk.Label(
#         panel, text="Your Health Knowledge Adventure",
#         font=("Arial", 13),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=8)

#     tk.Label(
#         panel,
#         text=f"🏆 Best Score: {high_data.get('score', 0)}",
#         font=("Arial", 13, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=8)

#     make_button(
#         panel, "🎯 START QUIZ", category_screen
#     ).pack(fill="x", pady=7)

#     make_button(
#         panel, "🏆 LEADERBOARD", show_leaderboard
#     ).pack(fill="x", pady=7)

#     make_button(
#         panel, "EXIT", root.destroy
#     ).pack(fill="x", pady=7)


# # ---------- CATEGORY SCREEN ----------

# def category_screen():
#     clear_screen()
#     header("SELECT CATEGORY")

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text="Choose Your Category",
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=12)

#     for category in quiz_data:
#         make_button(
#             panel, category,
#             lambda c=category: difficulty_screen(c)
#         ).pack(fill="x", pady=5)

#     make_button(
#         panel, "← HOME", home_screen
#     ).pack(fill="x", pady=10)


# # ---------- DIFFICULTY SCREEN ----------

# def difficulty_screen(category):
#     clear_screen()
#     header("SELECT DIFFICULTY")

#     panel = card(root)
#     panel.place(relx=0.5, rely=0.52, anchor="center")

#     tk.Label(
#         panel, text=category,
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=12)

#     tk.Label(
#         panel, text="Choose Your Level",
#         font=("Arial", 13),
#         bg=WHITE, fg=TEXT
#     ).pack(pady=8)

#     levels = [
#         ("Easy 🟢", "Easy"),
#         ("Medium 🟡", "Medium"),
#         ("Hard 🔴", "Hard"),
#         ("All Levels ⭐", "All")
#     ]

#     for label, level in levels:
#         make_button(
#             panel, label,
#             lambda l=level, c=category: start_quiz(c, l)
#         ).pack(fill="x", pady=6)

#     make_button(
#         panel, "← BACK",
#         category_screen
#     ).pack(fill="x", pady=8)


# # ---------- START QUIZ ----------

# def start_quiz(category, difficulty):
#     global selected_category, selected_difficulty
#     global questions, question_index, score
#     global category_scores, category_totals

#     selected_category = category
#     selected_difficulty = difficulty

#     questions = [
#         q for q in quiz_data[category]
#         if difficulty == "All" or q["difficulty"] == difficulty
#     ]

#     random.shuffle(questions)

#     question_index = 0
#     score = 0
#     category_scores = {category: 0}
#     category_totals = {category: len(questions)}

#     show_question()


# # ---------- SHOW QUESTION ----------

# def show_question():
#     global answer_locked, time_left

#     clear_screen()
#     header(selected_category.upper())

#     answer_locked = False
#     time_left = TIME_LIMIT

#     question = questions[question_index]
#     total = len(questions)

#     top = tk.Frame(root, bg=BG)
#     top.pack(fill="x", padx=35, pady=10)

#     tk.Label(
#         top,
#         text=f"Question {question_index + 1} / {total}   |   {selected_difficulty}",
#         font=("Arial", 13, "bold"),
#         bg=BG, fg=DARK
#     ).pack(anchor="w")

#     progress_style = ttk.Style()
#     progress_style.theme_use("clam")
#     progress_style.configure(
#         "Blue.Horizontal.TProgressbar",
#         troughcolor=LIGHT_BLUE,
#         background=BLUE,
#         thickness=12
#     )

#     progress = ttk.Progressbar(
#         top, maximum=total,
#         value=question_index + 1,
#         style="Blue.Horizontal.TProgressbar"
#     )
#     progress.pack(fill="x", pady=7)

#     timer_label = tk.Label(
#         top,
#         text=f"⏱ Time Left: {TIME_LIMIT}",
#         font=("Arial", 15, "bold"),
#         bg=BG, fg=BLUE
#     )
#     timer_label.pack(pady=3)

#     timer_bar = ttk.Progressbar(
#         top, maximum=TIME_LIMIT,
#         value=TIME_LIMIT,
#         style="Blue.Horizontal.TProgressbar"
#     )
#     timer_bar.pack(fill="x")

#     panel = card(root)
#     panel.pack(fill="both", expand=True, padx=35, pady=10)

#     tk.Label(
#         panel, text=question["question"],
#         font=("Arial", 17, "bold"),
#         bg=WHITE, fg=DARK,
#         wraplength=700,
#         justify="center"
#     ).pack(pady=15)

#     options_frame = tk.Frame(panel, bg=WHITE)
#     options_frame.pack(fill="x", padx=20, pady=10)

#     letters = ["A", "B", "C", "D"]

#     for i, option in enumerate(question["options"]):
#         b = tk.Button(
#             options_frame,
#             text=f"{letters[i]}. {option}",
#             font=("Arial", 13, "bold"),
#             bg=LIGHT_BLUE,
#             fg=DARK,
#             activebackground="#93C5FD",
#             activeforeground=DARK,
#             relief="flat",
#             anchor="w",
#             padx=15, pady=11,
#             cursor="hand2",
#             command=lambda a=option: check_answer(a)
#         )
#         b.pack(fill="x", pady=5)

#     make_button(
#         panel, "🏠 QUIT QUIZ",
#         confirm_quit, color=DARK
#     ).pack(pady=8)

#     update_timer(timer_label, timer_bar)


# # ---------- TIMER ----------

# def update_timer(label, bar):
#     global time_left, timer_job

#     if time_left <= 0:
#         timer_job = None
#         time_up()
#         return

#     label.config(
#         text=f"⏱ Time Left: {time_left} Seconds",
#         fg=RED if time_left <= 10 else BLUE
#     )
#     bar["value"] = time_left

#     time_left -= 1
#     timer_job = root.after(
#         1000,
#         lambda: update_timer(label, bar)
#     )


# def time_up():
#     global answer_locked

#     if answer_locked:
#         return

#     answer_locked = True
#     play_sound(False)

#     q = questions[question_index]

#     messagebox.showwarning(
#         "Time Up! ⏰",
#         f"Correct Answer: {q['answer']}\n\n"
#         f"Explanation: {q['explanation']}"
#     )

#     next_question()


# # ---------- ANSWER CHECK ----------

# def check_answer(answer):
#     global score, answer_locked

#     if answer_locked:
#         return

#     answer_locked = True
#     stop_timer()

#     q = questions[question_index]
#     correct = q["answer"]

#     if answer == correct:
#         score += 1
#         category_scores[selected_category] += 1
#         play_sound(True)

#         messagebox.showinfo(
#             "Correct! 🎉",
#             "Excellent! Correct Answer!\n\n"
#             f"📚 Explanation:\n{q['explanation']}"
#         )
#     else:
#         play_sound(False)

#         messagebox.showinfo(
#             "Wrong Answer ❌",
#             f"Your Answer: {answer}\n"
#             f"Correct Answer: {correct}\n\n"
#             f"📚 Explanation:\n{q['explanation']}"
#         )

#     next_question()


# # ---------- NEXT QUESTION ----------

# def next_question():
#     global question_index

#     question_index += 1

#     if question_index < len(questions):
#         show_question()
#     else:
#         result_screen()


# def confirm_quit():
#     if messagebox.askyesno(
#         "Quit Quiz",
#         "Are you sure you want to leave this quiz?"
#     ):
#         home_screen()


# # ---------- SAVE LEADERBOARD ----------

# def save_result():
#     global high_data, leaderboard

#     entry = {
#         "name": player_name,
#         "score": score,
#         "total": len(questions),
#         "category": selected_category,
#         "difficulty": selected_difficulty,
#         "date": datetime.now().strftime("%d-%m-%Y")
#     }

#     leaderboard.append(entry)

#     leaderboard.sort(
#         key=lambda x: (
#             x.get("score", 0),
#             x.get("total", 1)
#         ),
#         reverse=True
#     )

#     leaderboard = leaderboard[:10]
#     write_json(LEADER_FILE, leaderboard)

#     if score > high_data.get("score", 0):
#         high_data = {
#             "score": score,
#             "name": player_name
#         }
#         write_json(HIGH_FILE, high_data)


# # ---------- LEADERBOARD ----------

# def show_leaderboard():
#     clear_screen()
#     header("🏆 LEADERBOARD")

#     panel = card(root)
#     panel.pack(fill="both", expand=True, padx=30, pady=25)

#     tk.Label(
#         panel, text="TOP 10 PLAYERS",
#         font=("Arial", 20, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=10)

#     data = read_json(LEADER_FILE, [])

#     table_frame = tk.Frame(panel, bg=WHITE)
#     table_frame.pack(fill="both", expand=True)

#     columns = ("Rank", "Name", "Score", "Category", "Level")

#     tree = ttk.Treeview(
#         table_frame,
#         columns=columns,
#         show="headings",
#         height=10
#     )

#     for col in columns:
#         tree.heading(col, text=col)
#         tree.column(col, width=120, anchor="center")

#     tree.pack(fill="both", expand=True)

#     for i, item in enumerate(data[:10], 1):
#         tree.insert(
#             "", "end",
#             values=(
#                 i,
#                 item.get("name", ""),
#                 f"{item.get('score', 0)}/{item.get('total', 0)}",
#                 item.get("category", ""),
#                 item.get("difficulty", "")
#             )
#         )

#     if not data:
#         tk.Label(
#             panel, text="No scores yet. Play your first quiz!",
#             bg=WHITE, fg=TEXT
#         ).pack(pady=10)

#     make_button(
#         panel, "← HOME", home_screen
#     ).pack(pady=10)


# # ---------- CATEGORY-WISE SCORE ----------

# def show_category_scores(parent):
#     tk.Label(
#         parent, text="📊 CATEGORY-WISE SCORE",
#         font=("Arial", 14, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=8)

#     for category, points in category_scores.items():
#         total = category_totals.get(category, 0)

#         tk.Label(
#             parent,
#             text=f"{category}: {points} / {total}",
#             font=("Arial", 11, "bold"),
#             bg=WHITE, fg=BLUE
#         ).pack(pady=3)


# # ---------- CERTIFICATE ----------

# def create_certificate():
#     total = len(questions)
#     percent = round(score / total * 100)

#     filename = "Health_Quiz_Certificate_" + "".join(
#         c if c.isalnum() else "_" for c in player_name
#     ) + ".html"

#     certificate = f"""
# <!DOCTYPE html>
# <html>
# <head>
# <meta charset="UTF-8">
# <title>Health Quiz Certificate</title>
# <style>
# body {{
#     background: #eff6ff;
#     font-family: Arial, sans-serif;
#     text-align: center;
#     padding: 35px;
# }}
# .certificate {{
#     background: white;
#     border: 12px double #2563eb;
#     padding: 45px 20px;
#     max-width: 850px;
#     margin: auto;
# }}
# h1 {{ color: #1e3a8a; font-size: 38px; }}
# h2 {{ color: #2563eb; }}
# .name {{ font-size: 34px; color: #1d4ed8; }}
# p {{ font-size: 18px; color: #334155; }}
# .footer {{ margin-top: 50px; }}
# @media print {{
#     body {{ background: white; padding: 0; }}
#     .certificate {{ border: 12px double #2563eb; }}
#     button {{ display: none; }}
# }}
# </style>
# </head>
# <body>
# <div class="certificate">
# <h1>🏆 CERTIFICATE OF ACHIEVEMENT</h1>
# <h2>HEALTH QUIZ GAME</h2>
# <p>This certificate is proudly presented to</p>
# <div class="name">{html.escape(player_name)}</div>
# <p>For successfully completing the Health Quiz.</p>
# <p><b>Category:</b> {html.escape(selected_category)}</p>
# <p><b>Difficulty:</b> {html.escape(selected_difficulty)}</p>
# <p><b>Score:</b> {score} / {total}</p>
# <p><b>Percentage:</b> {percent}%</p>
# <p><b>Date:</b> {datetime.now().strftime("%d-%m-%Y")}</p>
# <div class="footer">
# <h2>Keep Learning • Keep Growing!</h2>
# <p>Health Quiz Game</p>
# </div>
# </div>
# <button onclick="window.print()">Print / Save as PDF</button>
# </body>
# </html>
# """

#     try:
#         with open(filename, "w", encoding="utf-8") as f:
#             f.write(certificate)

#         webbrowser.open(
#             "file://" + os.path.abspath(filename)
#         )

#         messagebox.showinfo(
#             "Certificate Created 🎓",
#             f"Certificate saved as:\n{filename}\n\n"
#             "Use Print → Save as PDF in your browser."
#         )
#     except OSError as error:
#         messagebox.showerror(
#             "Certificate Error",
#             str(error)
#         )


# # ---------- RESULT SCREEN ----------

# def result_screen():
#     clear_screen()
#     save_result()

#     total = len(questions)
#     percentage = round((score / total) * 100)

#     header("QUIZ COMPLETED")

#     panel = card(root)
#     panel.pack(
#         fill="both",
#         expand=True,
#         padx=35,
#         pady=15
#     )

#     if percentage == 100:
#         emoji = "🏆"
#         message = "PERFECT SCORE!"
#     elif percentage >= 80:
#         emoji = "🎉"
#         message = "EXCELLENT WORK!"
#     elif percentage >= 50:
#         emoji = "🌟"
#         message = "GREAT JOB!"
#     else:
#         emoji = "💪"
#         message = "KEEP PRACTICING!"

#     tk.Label(
#         panel, text=emoji,
#         font=("Segoe UI Emoji", 40),
#         bg=WHITE
#     ).pack(pady=3)

#     tk.Label(
#         panel, text=message,
#         font=("Arial", 21, "bold"),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=5)

#     tk.Label(
#         panel,
#         text=f"Congratulations, {player_name}!",
#         font=("Arial", 14, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"Your Score: {score} / {total}",
#         font=("Arial", 19, "bold"),
#         bg=WHITE, fg=BLUE
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"📊 Percentage: {percentage}%",
#         font=("Arial", 13, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     tk.Label(
#         panel,
#         text=f"🏆 Best Score: {high_data.get('score', 0)}",
#         font=("Arial", 12, "bold"),
#         bg=WHITE, fg=DARK
#     ).pack(pady=3)

#     show_category_scores(panel)

#     make_button(
#         panel, "🎓 GET CERTIFICATE",
#         create_certificate
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🏆 VIEW LEADERBOARD",
#         show_leaderboard
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🔄 PLAY AGAIN",
#         category_screen
#     ).pack(fill="x", pady=5)

#     make_button(
#         panel, "🏠 HOME",
#         home_screen
#     ).pack(fill="x", pady=5)


import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import random
import html
import webbrowser
from datetime import datetime

# ==========================================
# HEALTH QUIZ GAME
# SKY BLUE & WHITE PROFESSIONAL EDITION
# ==========================================

BG = "#EFF6FF"
DARK = "#1E3A8A"
BLUE = "#2563EB"
LIGHT_BLUE = "#DBEAFE"
WHITE = "#FFFFFF"
TEXT = "#1E293B"
GREEN = "#16A34A"
RED = "#DC2626"

TIME_LIMIT = 30
HIGH_FILE = "health_quiz_highscore.json"
LEADER_FILE = "health_quiz_leaderboard.json"

# ---------- SOUND EFFECTS ----------

def play_sound(correct=True):
    try:
        import winsound
        winsound.MessageBeep(
            winsound.MB_ICONASTERISK if correct
            else winsound.MB_ICONHAND
        )
    except Exception:
        try:
            root.bell()
        except Exception:
            pass


# ---------- QUIZ QUESTIONS ----------

raw_questions = {
    "Nutrition": [
        ("Which vitamin do we get from sunlight?",
         ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
         "Vitamin D", "Sunlight helps our skin produce Vitamin D."),
        ("Which food is rich in protein?",
         ["Rice", "Eggs", "Sugar", "Butter"],
         "Eggs", "Eggs provide protein needed for growth and repair."),
        ("Which mineral is important for bones?",
         ["Iron", "Calcium", "Sodium", "Iodine"],
         "Calcium", "Calcium helps maintain strong bones and teeth."),
        ("Which fruit is rich in Vitamin C?",
         ["Orange", "Banana", "Apple", "Grapes"],
         "Orange", "Oranges are a good source of Vitamin C."),
        ("Which is a healthy drink?",
         ["Soft Drink", "Water", "Soda", "Energy Drink"],
         "Water", "Water supports hydration and normal body functions."),
        ("Which food gives us energy?",
         ["Rice", "Water", "Salt", "Minerals"],
         "Rice", "Rice contains carbohydrates, an important energy source."),
        ("Which vegetable is rich in Vitamin A?",
         ["Carrot", "Potato", "Onion", "Cucumber"],
         "Carrot", "Carrots contain beta-carotene."),
        ("Which nutrient helps build muscles?",
         ["Protein", "Sugar", "Salt", "Water"],
         "Protein", "Protein supports muscle growth and tissue repair."),
        ("Which of these is a whole grain?",
         ["Oats", "Candy", "Chocolate", "Soda"],
         "Oats", "Oats are a whole grain that provides fibre."),
        ("Which food is a good source of calcium?",
         ["Milk", "Chips", "Candy", "Cola"],
         "Milk", "Milk provides calcium for bones and teeth.")
    ],

    "Fitness": [
        ("Which activity improves fitness?",
         ["Walking", "Sitting", "Watching TV", "Sleeping"],
         "Walking", "Walking is a simple form of physical activity."),
        ("Which exercise improves flexibility?",
         ["Yoga", "Gaming", "Sleeping", "Reading"],
         "Yoga", "Yoga can improve flexibility."),
        ("How many minutes of moderate exercise are recommended weekly for adults?",
         ["30", "60", "150", "500"],
         "150", "Adults are generally advised to do at least 150 minutes weekly."),
        ("Which organ pumps blood?",
         ["Lungs", "Heart", "Brain", "Stomach"],
         "Heart", "The heart pumps blood around the body."),
        ("What should you do before exercise?",
         ["Warm up", "Sleep", "Eat too much", "Nothing"],
         "Warm up", "A warm-up prepares the body for physical activity."),
        ("Which activity improves heart health?",
         ["Cycling", "Sitting", "Gaming", "Watching TV"],
         "Cycling", "Cycling supports cardiovascular fitness."),
        ("Which exercise helps improve balance?",
         ["Standing on one leg", "Sleeping", "Reading", "Eating"],
         "Standing on one leg", "This activity practices balance."),
        ("Why is stretching useful?",
         ["Improves flexibility", "Causes thirst", "Stops breathing", "Reduces sleep"],
         "Improves flexibility", "Stretching helps maintain range of motion."),
        ("Which is a good daily habit?",
         ["Regular movement", "No activity", "Skipping sleep", "Sitting all day"],
         "Regular movement", "Movement supports general health."),
        ("What should you do after exercise?",
         ["Cool down", "Run immediately again", "Skip water", "Avoid rest"],
         "Cool down", "A cool-down helps the body return to rest.")
    ],

    "Mental Health": [
        ("Which activity can help reduce stress?",
         ["Meditation", "Overthinking", "Skipping sleep", "Arguing"],
         "Meditation", "Meditation encourages relaxation and focus."),
        ("Which is important for mental health?",
         ["Good sleep", "No rest", "Isolation", "Excessive stress"],
         "Good sleep", "Adequate sleep supports emotional wellbeing."),
        ("Who can you talk to when feeling stressed?",
         ["Trusted person", "Nobody", "No one", "Stranger online"],
         "Trusted person", "Talking to someone trusted can help."),
        ("Which activity helps you relax?",
         ["Deep breathing", "Shouting", "Worrying", "Skipping meals"],
         "Deep breathing", "Slow breathing can help the body relax."),
        ("What is a healthy way to manage emotions?",
         ["Talk about feelings", "Ignore everyone", "Avoid sleep", "Stay angry"],
         "Talk about feelings", "Sharing feelings with someone trusted can help."),
        ("Which habit supports mental wellness?",
         ["Regular sleep", "No sleep", "Excessive worry", "No breaks"],
         "Regular sleep", "A consistent sleep routine supports wellbeing."),
        ("What can improve your mood?",
         ["Enjoyable activities", "Constant worry", "No rest", "Isolation"],
         "Enjoyable activities", "Positive activities support emotional wellbeing."),
        ("What does mindfulness mean?",
         ["Being present", "Ignoring everything", "Worrying about past", "Rushing"],
         "Being present", "Mindfulness means paying attention to the present."),
        ("Which is a healthy way to handle a problem?",
         ["Ask for support", "Hide every problem", "Panic", "Give up"],
         "Ask for support", "Trusted people can help us think through difficulties."),
        ("Which activity can help you feel calm?",
         ["Listening to relaxing music", "Shouting", "Arguing", "Overthinking"],
         "Listening to relaxing music", "Relaxing music may help some people unwind.")
    ],

    "Disease Prevention": [
        ("What should you do before eating?",
         ["Wash hands", "Touch face", "Skip washing", "Nothing"],
         "Wash hands", "Handwashing with soap helps remove germs."),
        ("Which habit helps prevent tooth decay?",
         ["Brush teeth", "Eat more sugar", "Skip brushing", "Never rinse"],
         "Brush teeth", "Brushing regularly helps remove plaque."),
        ("What protects us from many infectious diseases?",
         ["Vaccination", "Junk food", "No sleep", "Skipping water"],
         "Vaccination", "Vaccines train the immune system."),
        ("Which is a safe drinking water practice?",
         ["Drink clean water", "Drink dirty water", "Ignore cleanliness", "Use open containers"],
         "Drink clean water", "Clean water reduces waterborne illness."),
        ("What should you do when you cough or sneeze?",
         ["Cover mouth and nose", "Touch food", "Cough openly", "Ignore hygiene"],
         "Cover mouth and nose", "Covering coughs helps reduce germ spread."),
        ("How can you help prevent mosquito bites?",
         ["Use mosquito nets", "Keep standing water", "Ignore mosquitoes", "Avoid screens"],
         "Use mosquito nets", "Mosquito nets help prevent bites."),
        ("Which habit supports good hygiene?",
         ["Regular bathing", "Wearing dirty clothes", "Skipping handwashing", "Sharing towels"],
         "Regular bathing", "Personal hygiene helps keep the body clean."),
        ("Why should food be stored properly?",
         ["To prevent contamination", "To change its colour", "To add dust", "To attract insects"],
         "To prevent contamination", "Proper storage prevents food contamination."),
        ("Which action helps prevent the spread of germs?",
         ["Wash hands with soap", "Share used tissues", "Touch food with dirty hands", "Ignore hygiene"],
         "Wash hands with soap", "Soap and water help remove germs."),
        ("Who should you consult when you are unwell?",
         ["Healthcare professional", "Random stranger", "Nobody", "Social media only"],
         "Healthcare professional", "A qualified professional can provide appropriate advice.")
    ]
}


# ---------- CREATE QUIZ DATA ----------

quiz_data = {}

for category, items in raw_questions.items():
    quiz_data[category] = []

    for i, item in enumerate(items):

        level = (
            "Easy" if i < 4
            else "Medium" if i < 7
            else "Hard"
        )

        quiz_data[category].append({
            "question": item[0],
            "options": item[1],
            "answer": item[2],
            "explanation": (
                item[3] if len(item) > 3
                else "No explanation available."
            ),
            "difficulty": level
        })


# ---------- FILE FUNCTIONS ----------

def read_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError, TypeError):
        return default


def write_json(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except OSError:
        messagebox.showwarning(
            "Save Error",
            "Could not save data."
        )


high_data = read_json(HIGH_FILE, {"score": 0, "name": "None"})
leaderboard = read_json(LEADER_FILE, [])

if not isinstance(high_data, dict):
    high_data = {"score": 0, "name": "None"}

if not isinstance(leaderboard, list):
    leaderboard = []


# ---------- MAIN WINDOW ----------

root = tk.Tk()
root.title("Health Quiz Game")
root.geometry("950x760")
root.minsize(760, 650)
root.configure(bg=BG)

player_name = ""
selected_category = ""
selected_difficulty = "All"

questions = []
question_index = 0
score = 0
time_left = TIME_LIMIT
timer_job = None
answer_locked = False

category_scores = {}
category_totals = {}


# ---------- COMMON FUNCTIONS ----------

def stop_timer():
    global timer_job

    if timer_job is not None:
        try:
            root.after_cancel(timer_job)
        except tk.TclError:
            pass

        timer_job = None


def clear_screen():
    stop_timer()

    for widget in root.winfo_children():
        widget.destroy()


def header(title="HEALTH QUIZ GAME"):

    bar = tk.Frame(
        root,
        bg=DARK,
        height=70
    )

    bar.pack(fill="x")
    bar.pack_propagate(False)

    tk.Label(
        bar,
        text="♥  " + title + "  ♥",
        font=("Arial", 21, "bold"),
        bg=DARK,
        fg=WHITE
    ).pack(expand=True)


def card(parent):

    return tk.Frame(
        parent,
        bg=WHITE,
        padx=25,
        pady=20,
        highlightbackground="#93C5FD",
        highlightthickness=2
    )


def make_button(parent, text, command, color=BLUE):

    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 12, "bold"),
        bg=color,
        fg=WHITE,
        activebackground="#1D4ED8",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=11,
        bd=0
    )

    def on_enter(event):
        button.config(bg="#1D4ED8")

    def on_leave(event):
        button.config(bg=color)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

    return button


def animate_label(label, text, index=0):

    try:
        if not label.winfo_exists():
            return

        label.config(text=text[:index])

        if index < len(text):
            root.after(
                45,
                lambda: animate_label(label, text, index + 1)
            )

    except tk.TclError:
        pass


# ---------- WELCOME SCREEN ----------

def welcome_screen():

    clear_screen()
    root.configure(bg=BG)

    header("🏥 HEALTH QUIZ GAME")

    main = tk.Frame(root, bg=BG)
    main.pack(fill="both", expand=True)

    tk.Label(
        main,
        text="🩺       🧠       ❤️       🏃       🥗",
        font=("Segoe UI Emoji", 23),
        bg=BG,
        fg=BLUE
    ).pack(pady=(15, 4))

    panel = tk.Frame(
        main,
        bg=WHITE,
        padx=35,
        pady=22,
        highlightbackground="#60A5FA",
        highlightthickness=3
    )

    panel.pack(padx=35, pady=8)

    title = tk.Label(
        panel,
        text="",
        font=("Arial", 25, "bold"),
        bg=WHITE,
        fg=BLUE
    )

    title.pack(pady=8)

    animate_label(
        title,
        "WELCOME TO HEALTH QUIZ! ✨"
    )

    tk.Label(
        panel,
        text="🌟 LEARN • PLAY • STAY HEALTHY 🌟",
        font=("Arial", 14, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=8)

    tk.Label(
        panel,
        text="Test your knowledge with fun questions!",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).pack(pady=4)

    features = tk.Frame(panel, bg=WHITE)
    features.pack(pady=13)

    for emoji, label_text in [
        ("📚", "Learn"),
        ("🎯", "Play"),
        ("🏆", "Win"),
        ("🎓", "Earn")
    ]:

        item = tk.Frame(
            features,
            bg=LIGHT_BLUE,
            padx=13,
            pady=8
        )

        item.pack(side="left", padx=5)

        tk.Label(
            item,
            text=emoji,
            font=("Segoe UI Emoji", 22),
            bg=LIGHT_BLUE
        ).pack()

        tk.Label(
            item,
            text=label_text,
            font=("Arial", 10, "bold"),
            bg=LIGHT_BLUE,
            fg=DARK
        ).pack()

    tk.Label(
        panel,
        text="👤 ENTER PLAYER NAME",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=(10, 5))

    name_entry = tk.Entry(
        panel,
        font=("Arial", 15),
        justify="center",
        width=27,
        relief="solid",
        bd=1
    )

    name_entry.pack(ipady=7, pady=5)
    name_entry.focus_set()

    def continue_game():

        global player_name

        player_name = name_entry.get().strip()

        if not player_name:
            messagebox.showwarning(
                "Name Required ⚠️",
                "Please enter your name to start!"
            )
            return

        home_screen()

    name_entry.bind(
        "<Return>",
        lambda event: continue_game()
    )

    make_button(
        panel,
        "🚀 START YOUR ADVENTURE",
        continue_game
    ).pack(fill="x", pady=10)

    make_button(
        panel,
        "🏆 LEADERBOARD",
        show_leaderboard,
        color=DARK
    ).pack(fill="x", pady=4)

    tk.Label(
        main,
        text="💙 Your Health, Your Knowledge, Your Future! 💙",
        font=("Arial", 11, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=8)


# ---------- HOME SCREEN ----------

def home_screen():

    clear_screen()
    header()

    panel = card(root)
    panel.place(relx=0.5, rely=0.52, anchor="center")

    tk.Label(
        panel,
        text=f"Hello, {player_name}! 👋",
        font=("Arial", 24, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=10)

    tk.Label(
        panel,
        text="Your Health Knowledge Adventure",
        font=("Arial", 13),
        bg=WHITE,
        fg=BLUE
    ).pack(pady=8)

    tk.Label(
        panel,
        text=f"🏆 Best Score: {high_data.get('score', 0)}",
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=8)

    make_button(
        panel, "🎯 START QUIZ", category_screen
    ).pack(fill="x", pady=7)

    make_button(
        panel, "🏆 LEADERBOARD",
        show_leaderboard, color=DARK
    ).pack(fill="x", pady=7)

    make_button(
        panel, "EXIT", root.destroy, color=RED
    ).pack(fill="x", pady=7)


# ---------- CATEGORY SCREEN ----------

def category_screen():

    clear_screen()
    header("SELECT CATEGORY")

    panel = card(root)
    panel.place(relx=0.5, rely=0.52, anchor="center")

    tk.Label(
        panel,
        text="Choose Your Category",
        font=("Arial", 21, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=12)

    for category in quiz_data:

        make_button(
            panel,
            "📘 " + category,
            lambda c=category: difficulty_screen(c)
        ).pack(fill="x", pady=5)

    make_button(
        panel, "← HOME",
        home_screen, color=DARK
    ).pack(fill="x", pady=10)


# ---------- DIFFICULTY SCREEN ----------

def difficulty_screen(category):

    clear_screen()
    header("SELECT DIFFICULTY")

    panel = card(root)
    panel.place(relx=0.5, rely=0.52, anchor="center")

    tk.Label(
        panel,
        text=category,
        font=("Arial", 21, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=12)

    tk.Label(
        panel,
        text="Choose Your Level",
        font=("Arial", 13),
        bg=WHITE,
        fg=TEXT
    ).pack(pady=8)

    levels = [
        ("🟢 Easy", "Easy"),
        ("🟡 Medium", "Medium"),
        ("🔴 Hard", "Hard"),
        ("⭐ All Levels", "All")
    ]

    for label, level in levels:

        make_button(
            panel,
            label,
            lambda l=level, c=category: start_quiz(c, l)
        ).pack(fill="x", pady=6)

    make_button(
        panel,
        "← BACK",
        category_screen,
        color=DARK
    ).pack(fill="x", pady=8)


# ---------- START QUIZ ----------

def start_quiz(category, difficulty):

    global selected_category, selected_difficulty
    global questions, question_index, score
    global category_scores, category_totals

    selected_category = category
    selected_difficulty = difficulty

    questions = [
        q.copy()
        for q in quiz_data[category]
        if difficulty == "All"
        or q["difficulty"] == difficulty
    ]

    if not questions:
        messagebox.showwarning(
            "No Questions",
            "No questions are available for this level."
        )
        return

    random.shuffle(questions)

    question_index = 0
    score = 0

    category_scores = {category: 0}
    category_totals = {category: len(questions)}

    show_question()


# ---------- SHOW QUESTION ----------

def show_question():

    global answer_locked, time_left

    clear_screen()
    header(selected_category.upper())

    answer_locked = False
    time_left = TIME_LIMIT

    question = questions[question_index]
    total = len(questions)

    top = tk.Frame(root, bg=BG)
    top.pack(fill="x", padx=35, pady=10)

    tk.Label(
        top,
        text=f"Question {question_index + 1} / {total} | {selected_difficulty}",
        font=("Arial", 13, "bold"),
        bg=BG,
        fg=DARK
    ).pack(anchor="w")

    progress_style = ttk.Style()
    progress_style.theme_use("clam")

    progress_style.configure(
        "Blue.Horizontal.TProgressbar",
        troughcolor=LIGHT_BLUE,
        background=BLUE,
        thickness=12
    )

    progress = ttk.Progressbar(
        top,
        maximum=total,
        value=question_index + 1,
        style="Blue.Horizontal.TProgressbar"
    )

    progress.pack(fill="x", pady=7)

    timer_label = tk.Label(
        top,
        text=f"⏱ Time Left: {TIME_LIMIT}",
        font=("Arial", 15, "bold"),
        bg=BG,
        fg=BLUE
    )

    timer_label.pack(pady=3)

    timer_bar = ttk.Progressbar(
        top,
        maximum=TIME_LIMIT,
        value=TIME_LIMIT,
        style="Blue.Horizontal.TProgressbar"
    )

    timer_bar.pack(fill="x")

    panel = card(root)
    panel.pack(fill="both", expand=True, padx=35, pady=10)

    tk.Label(
        panel,
        text=question["question"],
        font=("Arial", 17, "bold"),
        bg=WHITE,
        fg=DARK,
        wraplength=750,
        justify="center"
    ).pack(pady=15)

    options_frame = tk.Frame(panel, bg=WHITE)
    options_frame.pack(fill="x", padx=20, pady=10)

    letters = ["A", "B", "C", "D"]

    for i, option in enumerate(question["options"]):

        letter = letters[i] if i < len(letters) else str(i + 1)

        tk.Button(
            options_frame,
            text=f"{letter}. {option}",
            font=("Arial", 13, "bold"),
            bg=LIGHT_BLUE,
            fg=DARK,
            activebackground="#93C5FD",
            activeforeground=DARK,
            relief="flat",
            anchor="w",
            padx=15,
            pady=11,
            cursor="hand2",
            command=lambda answer=option: check_answer(answer)
        ).pack(fill="x", pady=5)

    make_button(
        panel,
        "🏠 QUIT QUIZ",
        confirm_quit,
        color=DARK
    ).pack(pady=8)

    update_timer(timer_label, timer_bar)


# ---------- TIMER ----------

def update_timer(label, bar):

    global time_left, timer_job

    if time_left <= 0:
        timer_job = None
        time_up()
        return

    try:
        label.config(
            text=f"⏱ Time Left: {time_left} Seconds",
            fg=RED if time_left <= 10 else BLUE
        )

        bar["value"] = time_left

    except tk.TclError:
        timer_job = None
        return

    time_left -= 1

    timer_job = root.after(
        1000,
        lambda: update_timer(label, bar)
    )


def time_up():

    global answer_locked

    if answer_locked:
        return

    answer_locked = True
    play_sound(False)

    question = questions[question_index]

    messagebox.showwarning(
        "Time Up! ⏰",
        f"Correct Answer: {question['answer']}\n\n"
        f"Explanation: {question['explanation']}"
    )

    next_question()


# ---------- ANSWER CHECK ----------

def check_answer(answer):

    global score, answer_locked

    if answer_locked:
        return

    answer_locked = True
    stop_timer()

    question = questions[question_index]
    correct = question["answer"]

    if answer == correct:

        score += 1

        category_scores[selected_category] = (
            category_scores.get(selected_category, 0) + 1
        )

        play_sound(True)

        messagebox.showinfo(
            "Correct! 🎉",
            "Excellent! Correct Answer!\n\n"
            f"📚 Explanation:\n{question['explanation']}"
        )

    else:

        play_sound(False)

        messagebox.showinfo(
            "Wrong Answer ❌",
            f"Your Answer: {answer}\n"
            f"Correct Answer: {correct}\n\n"
            f"📚 Explanation:\n{question['explanation']}"
        )

    next_question()


# ---------- NEXT QUESTION ----------

def next_question():

    global question_index

    question_index += 1

    if question_index < len(questions):
        show_question()
    else:
        result_screen()


def confirm_quit():

    if messagebox.askyesno(
        "Quit Quiz",
        "Are you sure you want to leave this quiz?"
    ):
        home_screen()


# ---------- SAVE LEADERBOARD ----------

def save_result():

    global high_data, leaderboard

    entry = {
        "name": player_name,
        "score": score,
        "total": len(questions),
        "category": selected_category,
        "difficulty": selected_difficulty,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    leaderboard.append(entry)

    leaderboard.sort(
        key=lambda item: (
            item.get("score", 0),
            item.get("total", 1)
        ),
        reverse=True
    )

    leaderboard = leaderboard[:10]

    write_json(LEADER_FILE, leaderboard)

    if score > high_data.get("score", 0):

        high_data = {
            "score": score,
            "name": player_name
        }

        write_json(HIGH_FILE, high_data)


# ---------- LEADERBOARD ----------

def show_leaderboard():

    clear_screen()
    header("🏆 LEADERBOARD")

    panel = card(root)
    panel.pack(fill="both", expand=True, padx=30, pady=25)

    tk.Label(
        panel,
        text="TOP 10 PLAYERS 🏆",
        font=("Arial", 20, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=10)

    data = read_json(LEADER_FILE, [])

    if not isinstance(data, list):
        data = []

    table_frame = tk.Frame(panel, bg=WHITE)
    table_frame.pack(fill="both", expand=True)

    columns = (
        "Rank",
        "Name",
        "Score",
        "Category",
        "Level"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    for column in columns:

        tree.heading(column, text=column)

        tree.column(
            column,
            width=130,
            anchor="center"
        )

    tree.pack(fill="both", expand=True)

    for rank, item in enumerate(data[:10], 1):

        tree.insert(
            "",
            "end",
            values=(
                rank,
                item.get("name", ""),
                f"{item.get('score', 0)}/{item.get('total', 0)}",
                item.get("category", ""),
                item.get("difficulty", "")
            )
        )

    if not data:

        tk.Label(
            panel,
            text="No scores yet. Play your first quiz!",
            bg=WHITE,
            fg=TEXT
        ).pack(pady=10)

    make_button(
        panel,
        "← HOME",
        home_screen,
        color=DARK
    ).pack(pady=10)


# ---------- CATEGORY-WISE SCORE ----------

def show_category_scores(parent):

    tk.Label(
        parent,
        text="📊 CATEGORY-WISE SCORE",
        font=("Arial", 14, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=8)

    for category, points in category_scores.items():

        total = category_totals.get(category, 0)

        tk.Label(
            parent,
            text=f"{category}: {points} / {total}",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=BLUE
        ).pack(pady=3)


# ---------- PROFESSIONAL CERTIFICATE ----------

def create_certificate():

    total = len(questions)

    if total == 0:
        messagebox.showerror(
            "Certificate Error",
            "No quiz result is available."
        )
        return

    percent = round(score / total * 100)

    safe_name = "".join(
        char if char.isalnum() else "_"
        for char in player_name
    ).strip("_") or "Player"

    filename = f"Health_Quiz_Certificate_{safe_name}.html"

    certificate = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Health Quiz Certificate</title>

<style>
* {{ box-sizing: border-box; }}

body {{
    margin: 0;
    padding: 30px;
    background: #DBEAFE;
    font-family: Arial, sans-serif;
    text-align: center;
}}

.certificate {{
    max-width: 1050px;
    margin: 0 auto;
    padding: 12px;
    background: #fff;
    border: 8px double #D4AF37;
}}

.inner {{
    border: 3px solid #2563EB;
    padding: 30px 25px;
    background: linear-gradient(135deg, #fff, #EFF6FF);
}}

.top-icons {{
    font-size: 48px;
}}

h1 {{
    color: #1E3A8A;
    font-size: 36px;
}}

.subtitle {{
    color: #2563EB;
    font-size: 20px;
    font-weight: bold;
    letter-spacing: 4px;
}}

.presented {{
    color: #475569;
    font-size: 18px;
}}

.name {{
    display: inline-block;
    color: #1D4ED8;
    font-size: 38px;
    font-weight: bold;
    padding: 8px 35px;
    border-bottom: 3px solid #D4AF37;
}}

.description {{
    color: #334155;
    font-size: 17px;
    line-height: 1.6;
}}

.details {{
    max-width: 620px;
    margin: 22px auto;
    padding: 14px 25px;
    background: #DBEAFE;
    border-radius: 10px;
    text-align: left;
}}

.details p {{
    color: #1E3A8A;
    font-size: 17px;
}}

.achievement {{
    color: #B7791F;
    font-size: 21px;
    font-weight: bold;
}}

.footer {{
    display: flex;
    justify-content: space-around;
    margin: 45px auto 5px;
    color: #1E3A8A;
}}

.signature {{
    width: 210px;
    border-top: 2px solid #1E3A8A;
    padding-top: 8px;
}}

.print-btn {{
    margin: 25px;
    padding: 14px 30px;
    background: #2563EB;
    color: white;
    border: 0;
    border-radius: 8px;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
}}

@media print {{
    body {{
        background: white;
        padding: 0;
    }}

    .certificate {{
        box-shadow: none;
    }}

    .print-btn {{
        display: none;
    }}

    @page {{
        size: landscape;
        margin: 10mm;
    }}
}}
</style>
</head>

<body>

<div class="certificate">

<div class="inner">

<div class="top-icons">🏆 🎓 🏆</div>

<h1>CERTIFICATE OF ACHIEVEMENT</h1>

<div class="subtitle">
HEALTH QUIZ GAME
</div>

<p class="presented">
This certificate is proudly presented to
</p>

<div class="name">
{html.escape(player_name)}
</div>

<p class="description">
For successfully completing the Health Quiz Game.<br>
In recognition of knowledge, learning and achievement.
</p>

<div class="details">

<p>📚 <b>Category:</b> {html.escape(selected_category)}</p>

<p>🎯 <b>Difficulty:</b> {html.escape(selected_difficulty)}</p>

<p>🏆 <b>Final Score:</b> {score} / {total}</p>

<p>📊 <b>Percentage:</b> {percent}%</p>

<p>📅 <b>Date:</b> {datetime.now().strftime("%d-%m-%Y")}</p>

</div>

<div class="achievement">
🌟 KEEP LEARNING • KEEP GROWING! 🌟
</div>

<div class="footer">

<div class="signature">
Quiz Achievement
</div>

<div class="signature">
Health Quiz Game
</div>

</div>

</div>
</div>

<button class="print-btn" onclick="window.print()">
🖨️ PRINT / SAVE AS PDF
</button>

</body>
</html>
"""

    try:

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(certificate)

        webbrowser.open(
            "file://" + os.path.abspath(filename)
        )

        messagebox.showinfo(
            "Certificate Created 🎓",
            "Your professional certificate is ready!\n\n"
            "In the browser choose Print → Save as PDF."
        )

    except OSError as error:

        messagebox.showerror(
            "Certificate Error",
            str(error)
        )


# ---------- RESULT SCREEN ----------

def result_screen():

    clear_screen()
    save_result()

    total = len(questions)

    percentage = (
        round((score / total) * 100)
        if total else 0
    )

    header("QUIZ COMPLETED")

    panel = card(root)

    panel.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=15
    )

    if percentage == 100:
        emoji = "🏆"
        message = "PERFECT SCORE!"

    elif percentage >= 80:
        emoji = "🎉"
        message = "EXCELLENT WORK!"

    elif percentage >= 50:
        emoji = "🌟"
        message = "GREAT JOB!"

    else:
        emoji = "💪"
        message = "KEEP PRACTICING!"

    tk.Label(
        panel,
        text=emoji,
        font=("Segoe UI Emoji", 40),
        bg=WHITE
    ).pack(pady=3)

    tk.Label(
        panel,
        text=message,
        font=("Arial", 21, "bold"),
        bg=WHITE,
        fg=BLUE
    ).pack(pady=5)

    tk.Label(
        panel,
        text=f"Congratulations, {player_name}! 🎊",
        font=("Arial", 14, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=3)

    tk.Label(
        panel,
        text=f"Your Score: {score} / {total}",
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=BLUE
    ).pack(pady=3)

    tk.Label(
        panel,
        text=f"📊 Percentage: {percentage}%",
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=3)

    tk.Label(
        panel,
        text=f"🏆 Best Score: {high_data.get('score', 0)}",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=3)

    show_category_scores(panel)

    make_button(
        panel,
        "🎓 GET CERTIFICATE",
        create_certificate
    ).pack(fill="x", pady=4)

    make_button(
        panel,
        "🏆 VIEW LEADERBOARD",
        show_leaderboard,
        color=DARK
    ).pack(fill="x", pady=4)

    make_button(
        panel,
        "🔄 PLAY AGAIN",
        category_screen
    ).pack(fill="x", pady=4)

    make_button(
        panel,
        "🏠 HOME",
        home_screen,
        color=DARK
    ).pack(fill="x", pady=4)


# ---------- START PROGRAM ----------

welcome_screen()
root.mainloop()




