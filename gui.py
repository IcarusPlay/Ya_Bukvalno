import tkinter as tk
from config import COLORS, FONTS, WINDOW_TITLE, WINDOW_SIZE, RESIZABLE, TRIGGER_PHRASE
from logic import load_characters, get_random_character, is_trigger

PLACEHOLDER = "Напиши «Я буквально»..."


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        load_characters()
        self._build_window()
        self._build_header()
        self._build_input()
        self._build_card()

    # ── Окно ──────────────────────────────────────────────────────────────
    def _build_window(self):
        self.title(WINDOW_TITLE)
        self.geometry(WINDOW_SIZE)
        self.configure(bg=COLORS["bg"])
        self.resizable(RESIZABLE, RESIZABLE)

    # ── Заголовок ─────────────────────────────────────────────────────────
    def _build_header(self):
        tk.Label(self, text="Я буквально...",
                 bg=COLORS["bg"], fg=COLORS["accent"],
                 font=FONTS["title"]).pack(pady=(28, 4))
        tk.Label(self, text="Кто ты сегодня?",
                 bg=COLORS["bg"], fg=COLORS["subtext"],
                 font=FONTS["subtitle"]).pack(pady=(0, 20))

    # ── Поле ввода + кнопка ───────────────────────────────────────────────
    def _build_input(self):
        frame = tk.Frame(self, bg=COLORS["bg"])
        frame.pack(padx=20, fill="x")

        self.entry_var = tk.StringVar(value=PLACEHOLDER)
        self.entry = tk.Entry(
            frame, textvariable=self.entry_var,
            bg=COLORS["entry_bg"], fg=COLORS["subtext"],
            insertbackground=COLORS["text"],
            font=FONTS["entry"], relief="flat", bd=0,
            highlightthickness=1,
            highlightbackground=COLORS["accent2"],
            highlightcolor=COLORS["accent"],
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=9, ipadx=10)
        self.entry.bind("<FocusIn>",  self._on_entry_click)
        self.entry.bind("<FocusOut>", self._on_focus_out)
        self.entry.bind("<Return>",   self._on_submit)

        tk.Button(
            frame, text="→",
            bg=COLORS["btn"], fg="white",
            font=FONTS["btn"], relief="flat", bd=0,
            activebackground=COLORS["btn_hover"],
            activeforeground="white", cursor="hand2",
            command=self._on_submit, padx=14,
        ).pack(side="left", padx=(8, 0), ipady=6)

    # ── Карточка результата (скрыта до первого запроса) ───────────────────
    def _build_card(self):
        self.card_frame = tk.Frame(self, bg=COLORS["card"], bd=0)

        self.name_var     = tk.StringVar()
        self.universe_var = tk.StringVar()

        tk.Label(self.card_frame, textvariable=self.name_var,
                 bg=COLORS["card"], fg=COLORS["text"],
                 font=FONTS["name"], anchor="w"
                 ).pack(fill="x", padx=18, pady=(16, 2))

        tk.Label(self.card_frame, textvariable=self.universe_var,
                 bg=COLORS["card"], fg=COLORS["subtext"],
                 font=FONTS["universe"], anchor="w"
                 ).pack(fill="x", padx=18, pady=(0, 8))

        tk.Frame(self.card_frame, bg=COLORS["accent2"], height=1
                 ).pack(fill="x", padx=18, pady=(0, 6))

        self.tags_frame = tk.Frame(self.card_frame, bg=COLORS["card"])
        self.tags_frame.pack(fill="x", padx=14, pady=(0, 10))

        tk.Button(
            self.card_frame, text="↺  Ещё раз",
            bg=COLORS["accent2"], fg="white",
            font=FONTS["roll"], relief="flat", bd=0,
            activebackground="#6a44a0", activeforeground="white",
            cursor="hand2", command=self._roll_again, padx=12,
        ).pack(anchor="e", padx=18, pady=(0, 14))

    # ── Логика отображения ────────────────────────────────────────────────
    def _show_character(self, char: dict):
        self.name_var.set(char["name"])
        self.universe_var.set("🎬 " + char["universe"])
        for w in self.tags_frame.winfo_children():
            w.destroy()
        for tag in char["tags"]:
            tk.Label(
                self.tags_frame, text=tag,
                bg=COLORS["tag_bg"], fg=COLORS["tag_fg"],
                font=FONTS["tag"], padx=8, pady=3, relief="flat", bd=0,
            ).pack(side="left", padx=4, pady=4)
        self.card_frame.pack(fill="x", padx=20, pady=(16, 20))

    # ── Обработчики событий ───────────────────────────────────────────────
    def _on_submit(self, _event=None):
        text = self.entry_var.get()
        if is_trigger(text, TRIGGER_PHRASE):
            self._show_character(get_random_character())
            self.entry_var.set("")
            self.entry.config(fg=COLORS["text"])
        else:
            self.entry.config(fg=COLORS["accent"])

    def _roll_again(self):
        self._show_character(get_random_character())

    def _on_entry_click(self, _event=None):
        if self.entry_var.get() == PLACEHOLDER:
            self.entry_var.set("")
            self.entry.config(fg=COLORS["text"])

    def _on_focus_out(self, _event=None):
        if self.entry_var.get() == "":
            self.entry_var.set(PLACEHOLDER)
            self.entry.config(fg=COLORS["subtext"])
