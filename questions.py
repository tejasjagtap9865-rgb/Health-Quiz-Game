
# ---------- PROFESSIONAL HOME SCREEN ----------

def home_screen():

    clear_screen()
    root.configure(bg="#EFF6FF")
    header("🏥 HEALTH QUIZ GAME")

    # MAIN CONTAINER
    main = tk.Frame(root, bg="#EFF6FF")
    main.pack(fill="both", expand=True, padx=25, pady=15)

    # WELCOME BANNER
    banner = tk.Frame(
        main,
        bg="#FFFFFF",
        padx=20,
        pady=15,
        highlightbackground="#60A5FA",
        highlightthickness=2
    )
    banner.pack(fill="x", pady=8)

    tk.Label(
        banner,
        text="👋 Welcome Back!",
        font=("Arial", 25, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(pady=5)

    tk.Label(
        banner,
        text=f"Hello, {player_name}! Ready for your health adventure?",
        font=("Arial", 12),
        bg=WHITE,
        fg=TEXT
    ).pack(pady=4)

    tk.Label(
        banner,
        text="🩺  LEARN  •  PLAY  •  STAY HEALTHY  🩺",
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=BLUE
    ).pack(pady=7)

    # STATISTICS SECTION
    stats = tk.Frame(main, bg="#EFF6FF")
    stats.pack(fill="x", pady=10)

    stat_items = [
        ("📚", "TOTAL QUESTIONS", "40"),
        ("🏆", "BEST SCORE", str(high_data.get("score", 0))),
        ("🎯", "LEVELS", "3")
    ]

    for emoji, title_text, value in stat_items:

        box = tk.Frame(
            stats,
            bg=WHITE,
            padx=12,
            pady=12,
            highlightbackground="#BFDBFE",
            highlightthickness=1
        )

        box.pack(side="left", expand=True, fill="x", padx=5)

        tk.Label(
            box,
            text=emoji,
            font=("Segoe UI Emoji", 23),
            bg=WHITE
        ).pack()

        tk.Label(
            box,
            text=value,
            font=("Arial", 19, "bold"),
            bg=WHITE,
            fg=BLUE
        ).pack()

        tk.Label(
            box,
            text=title_text,
            font=("Arial", 9, "bold"),
            bg=WHITE,
            fg=DARK
        ).pack()

    # CATEGORY HEADING
    tk.Label(
        main,
        text="EXPLORE HEALTH CATEGORIES",
        font=("Arial", 17, "bold"),
        bg="#EFF6FF",
        fg=DARK
    ).pack(pady=(13, 8))

    # CATEGORY CARDS
    categories_frame = tk.Frame(main, bg="#EFF6FF")
    categories_frame.pack(fill="x", pady=5)

    category_info = [
        ("🥗", "Nutrition", "Healthy Food & Vitamins"),
        ("🏃", "Fitness", "Exercise & Active Life"),
        ("🧠", "Mental Health", "Mind & Wellness"),
        ("🛡️", "Disease Prevention", "Hygiene & Safety")
    ]

    for emoji, category, description in category_info:

        category_card = tk.Frame(
            categories_frame,
            bg=WHITE,
            padx=8,
            pady=12,
            highlightbackground="#93C5FD",
            highlightthickness=2,
            cursor="hand2"
        )

        category_card.pack(
            side="left",
            expand=True,
            fill="both",
            padx=4
        )

        tk.Label(
            category_card,
            text=emoji,
            font=("Segoe UI Emoji", 27),
            bg=WHITE
        ).pack(pady=3)

        tk.Label(
            category_card,
            text=category,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=DARK,
            wraplength=145
        ).pack(pady=3)

        tk.Label(
            category_card,
            text=description,
            font=("Arial", 8),
            bg=WHITE,
            fg=TEXT,
            wraplength=145
        ).pack(pady=3)

        # CLICK CATEGORY CARD
        def open_category(event, c=category):
            difficulty_screen(c)

        category_card.bind("<Button-1>", open_category)

        for child in category_card.winfo_children():
            child.bind("<Button-1>", open_category)

    # MAIN START BUTTON
    start_btn = make_button(
        main,
        "🚀  START YOUR QUIZ",
        category_screen,
        color="#2563EB"
    )

    start_btn.pack(fill="x", pady=(17, 8))

    # BOTTOM BUTTONS
    bottom = tk.Frame(main, bg="#EFF6FF")
    bottom.pack(fill="x", pady=5)

    make_button(
        bottom,
        "🏆 LEADERBOARD",
        show_leaderboard,
        color=DARK
    ).pack(side="left", expand=True, fill="x", padx=5)

    make_button(
        bottom,
        "📖 HOW TO PLAY",
        lambda: messagebox.showinfo(
            "How to Play",
            "1. Select a health category.\n"
            "2. Choose your difficulty level.\n"
            "3. Answer questions within 30 seconds.\n"
            "4. Get points for correct answers.\n"
            "5. Earn your achievement certificate!"
        ),
        color="#0284C7"
    ).pack(side="left", expand=True, fill="x", padx=5)

    make_button(
        bottom,
        "❌ EXIT",
        root.destroy,
        color=RED
    ).pack(side="left", expand=True, fill="x", padx=5)

    # FOOTER
    tk.Label(
        main,
        text="💙 HEALTH QUIZ GAME | LEARN • GROW • STAY HEALTHY",
        font=("Arial", 9, "bold"),
        bg="#EFF6FF",
        fg=DARK
    ).pack(pady=10)
