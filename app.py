import customtkinter as ctk
import random

# ============================================================
# ORIGINAL CODE FROM pythonnn.py (untouched)
# ============================================================

def spin_row():
    symbole = ["🧀","🍋","🍒","✨","🔔"]
    return [random.choice(symbole) for symbol in range(3) ]

def print_row(TRow):
    print(" | ".join(TRow))

def get_payout(row,bet):
    if row[0]== row[1] == row[2]:
        return bet * 4
    else: 
        return 0

# ============================================================
# GUI WRAPPER (uses the original code above)
# ============================================================


class SlotMachineApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🎰 Slot Machine Game")
        self.geometry("420x520")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.balence = 100
        self.spinning = False

        self._build_ui()

    def _build_ui(self):
        # Title
        ctk.CTkLabel(self, text="🎰 Slot Machine", font=("Segoe UI", 28, "bold"),
                      text_color="#FFD700").pack(pady=(20, 5))
        ctk.CTkLabel(self, text="this is your sambols 🧀🍋🍒✨🔔",
                      font=("Segoe UI", 13), text_color="#888").pack()

        # Balance (same as: print(f"this your balence {balence}"))
        self.balance_label = ctk.CTkLabel(self, text=f"this your balence ${self.balence}",
                                           font=("Segoe UI", 22, "bold"),
                                           text_color="#FFD700")
        self.balance_label.pack(pady=(20, 10))

        # Reels frame
        reels_frame = ctk.CTkFrame(self, fg_color="#1a1a2e", corner_radius=16)
        reels_frame.pack(pady=10, padx=40, fill="x")

        self.reel_labels = []
        reels_inner = ctk.CTkFrame(reels_frame, fg_color="transparent")
        reels_inner.pack(pady=20)
        for i in range(3):
            lbl = ctk.CTkLabel(reels_inner, text="❓", font=("Segoe UI Emoji", 48),
                                width=80, height=80,
                                fg_color="#0d0d1a", corner_radius=12)
            lbl.grid(row=0, column=i, padx=8)
            self.reel_labels.append(lbl)

        # Result message
        self.result_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 15, "bold"))
        self.result_label.pack(pady=(5, 10))

        # Bet input (same as: bet = input("entre your amount  bet : "))
        bet_frame = ctk.CTkFrame(self, fg_color="transparent")
        bet_frame.pack(pady=5)
        ctk.CTkLabel(bet_frame, text="entre your amount bet :", font=("Segoe UI", 13),
                      text_color="#aaa").grid(row=0, column=0, padx=(0, 10))
        self.bet_entry = ctk.CTkEntry(bet_frame, width=100, font=("Segoe UI", 14),
                                       placeholder_text="10", justify="center")
        self.bet_entry.grid(row=0, column=1)
        self.bet_entry.insert(0, "10")

        # Spin button
        self.spin_btn = ctk.CTkButton(self, text="🎰  SPIN", font=("Segoe UI", 18, "bold"),
                                       height=45, corner_radius=12,
                                       fg_color="#FFD700", text_color="#000",
                                       hover_color="#FFC000",
                                       command=self.spin)
        self.spin_btn.pack(pady=(10, 5), padx=60, fill="x")

        # Restart button (hidden)
        self.restart_btn = ctk.CTkButton(self, text="🔄 Play Again", font=("Segoe UI", 14),
                                          height=35, corner_radius=10,
                                          fg_color="#333", hover_color="#444",
                                          command=self.restart)

        # Symbols key
        ctk.CTkLabel(self, text="🧀  🍋  🍒  ✨  🔔", font=("Segoe UI Emoji", 20)).pack(pady=(10, 15))

    def spin(self):
        bet = self.bet_entry.get()

        # Same as: if not bet.isdigit()
        if not bet.isdigit():
            self.result_label.configure(text="not valide please entre num", text_color="#FF6B6B")
            return
        bet = int(bet)

        # Same as: if bet > balence
        if bet > self.balence:
            self.result_label.configure(text="the bet most be less than balence", text_color="#FF6B6B")
            return

        # Same as: if bet <= 0
        if bet <= 0:
            self.result_label.configure(text="bet most be greater than 0", text_color="#FF6B6B")
            return

        # Same as: balence -= bet
        self.balence -= bet
        self.balance_label.configure(text=f"this your balence ${self.balence}")
        self.spin_btn.configure(state="disabled")
        self.result_label.configure(text="")

        # Spin animation
        self._animate_spin(0, bet)

    def _animate_spin(self, step, bet):
        symbole = ["🧀","🍋","🍒","✨","🔔"]
        if step < 12:
            for lbl in self.reel_labels:
                lbl.configure(text=random.choice(symbole))
            self.after(80, self._animate_spin, step + 1, bet)
        else:
            # Same as: row = spin_row()
            row = spin_row()
            # Same as: print_row(row) → GUI version
            for i, lbl in enumerate(self.reel_labels):
                lbl.configure(text=row[i])

            # Same as: payout = get_payout(row, bet)
            payout = get_payout(row, bet)

            if payout > 0:
                # Same as: print(f"you won ${payout}")
                self.balence += payout
                self.result_label.configure(text=f"you won ${payout}", text_color="#00FF88")
            else:
                # Same as: print("you been lost try again")
                self.result_label.configure(text="you been lost try again", text_color="#FF6B6B")

            # Same as: balence += payout
            self.balance_label.configure(text=f"this your balence ${self.balence}")
            self.spin_btn.configure(state="normal")

            # Same as: while balence > 0 (exit loop when 0)
            if self.balence <= 0:
                self.result_label.configure(
                    text=f"this your balence you can take it ${self.balence}",
                    text_color="#FF6B6B")
                self.spin_btn.pack_forget()
                self.restart_btn.pack(pady=5, padx=60, fill="x")

    def restart(self):
        self.balence = 100
        self.balance_label.configure(text=f"this your balence ${self.balence}")
        self.result_label.configure(text="")
        for lbl in self.reel_labels:
            lbl.configure(text="❓")
        self.bet_entry.delete(0, "end")
        self.bet_entry.insert(0, "10")
        self.restart_btn.pack_forget()
        self.spin_btn.pack(pady=(10, 5), padx=60, fill="x")


if __name__ == "__main__":
    app = SlotMachineApp()
    app.mainloop()
