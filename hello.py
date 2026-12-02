import time
import sys
import os
import random

# ANSI Styling & Cursor Control
COLORS = [
    "\033[91m",  # Red
    "\033[93m",  # Yellow
    "\033[92m",  # Green
    "\033[96m",  # Cyan
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
]
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

# 5-line Pure ASCII Banner Font (100% terminal compatible)
BLOCK_FONT = {
    "A": ["  ###  ", " #   # ", " ##### ", " #   # ", " #   # "],
    "B": [" ####  ", " #   # ", " ####  ", " #   # ", " ####  "],
    "C": ["  #### ", " #     ", " #     ", " #     ", "  #### "],
    "D": [" ####  ", " #   # ", " #   # ", " #   # ", " ####  "],
    "E": [" ##### ", " #     ", " ####  ", " #     ", " ##### "],
    "F": [" ##### ", " #     ", " ####  ", " #     ", " #     "],
    "G": ["  #### ", " #     ", " #  ## ", " #   # ", "  #### "],
    "H": [" #   # ", " #   # ", " ##### ", " #   # ", " #   # "],
    "I": [" ##### ", "   #   ", "   #   ", "   #   ", " ##### "],
    "J": ["   ### ", "    #  ", "    #  ", " #  #  ", "  ##   "],
    "K": [" #   # ", " #  #  ", " ###   ", " #  #  ", " #   # "],
    "L": [" #     ", " #     ", " #     ", " #     ", " ##### "],
    "M": [" #   # ", " ## ## ", " # # # ", " #   # ", " #   # "],
    "N": [" #   # ", " ##  # ", " # # # ", " #  ## ", " #   # "],
    "O": ["  ###  ", " #   # ", " #   # ", " #   # ", "  ###  "],
    "P": [" ####  ", " #   # ", " ####  ", " #     ", " #     "],
    "Q": ["  ###  ", " #   # ", " # # # ", " #  ## ", "  #### "],
    "R": [" ####  ", " #   # ", " ####  ", " #  #  ", " #   # "],
    "S": ["  #### ", " #     ", "  ###  ", "     # ", " ####  "],
    "T": [" ##### ", "   #   ", "   #   ", "   #   ", "   #   "],
    "U": [" #   # ", " #   # ", " #   # ", " #   # ", "  ###  "],
    "V": [" #   # ", " #   # ", " #   # ", "  # #  ", "   #   "],
    "W": [" #   # ", " #   # ", " # # # ", " ## ## ", " #   # "],
    "X": [" #   # ", "  # #  ", "   #   ", "  # #  ", " #   # "],
    "Y": [" #   # ", "  # #  ", "   #   ", "   #   ", "   #   "],
    "Z": [" ##### ", "    #  ", "   #   ", "  #    ", " ##### "],
    "0": ["  ###  ", " #  ## ", " # # # ", " ##  # ", "  ###  "],
    "1": ["   #   ", "  ##   ", "   #   ", "   #   ", " ##### "],
    "2": ["  ###  ", " #   # ", "   ##  ", "  #    ", " ##### "],
    "3": [" ####  ", "     # ", "  ###  ", "     # ", " ####  "],
    "4": [" #  #  ", " #  #  ", " ##### ", "    #  ", "    #  "],
    "5": [" ##### ", " #     ", " ####  ", "     # ", " ####  "],
    "6": ["  #### ", " #     ", " ####  ", " #   # ", "  ###  "],
    "7": [" ##### ", "    #  ", "   #   ", "  #    ", "  #    "],
    "8": ["  ###  ", " #   # ", "  ###  ", " #   # ", "  ###  "],
    "9": ["  ###  ", " #   # ", "  #### ", "     # ", " ####  "],
    "-": ["       ", "       ", " ##### ", "       ", "       "],
    " ": ["       ", "       ", "       ", "       ", "       "],
}


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def loading_bar(width=28):
    print(f"{DIM}  Preparing custom terminal showcase...{RESET}")
    for i in range(width + 1):
        percent = int((i / width) * 100)
        filled = "#" * i
        empty = "-" * (width - i)
        color = COLORS[(i // 4) % len(COLORS)]
        sys.stdout.write(f"\r  {color}[{filled}{empty}]{RESET} {BOLD}{percent:3d}%{RESET}")
        sys.stdout.flush()
        time.sleep(0.04)
    print("\n")
    time.sleep(0.3)


def matrix_scramble(name):
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*"
    revealed = [" "] * len(name)

    for idx, target_char in enumerate(name):
        for _ in range(7):
            temp = "".join(
                revealed[j] if j < idx else random.choice(chars)
                for j in range(len(name))
            )
            sys.stdout.write(f"\r  \033[92m{BOLD}[DECRYPTING] {temp}{RESET}")
            sys.stdout.flush()
            time.sleep(0.025)
        revealed[idx] = target_char

    sys.stdout.write(f"\r  \033[92m{BOLD}[UNLOCKED]   {''.join(revealed)}{RESET}   \n\n")
    sys.stdout.flush()
    time.sleep(0.4)


def typewriter_box(name):
    subtitle = "PYTHON LAB 01 - DEVELOPER SHOWCASE"
    inner_width = max(len(name), len(subtitle)) + 8
    border = "=" * inner_width

    print(f"  \033[96m+{border}+")
    sub_pad = inner_width - len(subtitle)
    left_sub = sub_pad // 2
    right_sub = sub_pad - left_sub
    print(f"  |{' ' * left_sub}{DIM}{subtitle}{RESET}\033[96m{' ' * right_sub}|")
    print(f"  +{border}+")

    name_pad = inner_width - len(name)
    left_name = name_pad // 2
    right_name = name_pad - left_name
    sys.stdout.write(f"  |{' ' * left_name}")
    sys.stdout.flush()

    for i, char in enumerate(name):
        color = COLORS[i % len(COLORS)]
        sys.stdout.write(f"{BOLD}{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(0.1)

    print(f"\033[96m{' ' * right_name}|")
    print(f"  +{border}+{RESET}\n")
    time.sleep(0.5)


def big_ascii_banner(name, cycles=12):
    upper_name = name.upper()
    rows = [""] * 5
    for ch in upper_name:
        glyph = BLOCK_FONT.get(ch, BLOCK_FONT[" "])
        for r in range(5):
            rows[r] += glyph[r]

    for r in range(5):
        print(f"  {BOLD}\033[96m{rows[r]}{RESET}")
        time.sleep(0.08)

    for step in range(cycles):
        sys.stdout.write("\033[5A")
        for r in range(5):
            color = COLORS[(r + step) % len(COLORS)]
            sys.stdout.write(f"\r  {BOLD}{color}{rows[r]}{RESET}\n")
        sys.stdout.flush()
        time.sleep(0.1)
    print()


def fireworks_finale(name, bursts=8):
    sparks = ["*", "+", "x", "o", "@", "#"]
    for b in range(bursts):
        left_burst = " ".join(
            f"{COLORS[random.randint(0, len(COLORS)-1)]}{random.choice(sparks)}"
            for _ in range(3)
        )
        right_burst = " ".join(
            f"{COLORS[random.randint(0, len(COLORS)-1)]}{random.choice(sparks)}"
            for _ in range(3)
        )
        name_color = COLORS[b % len(COLORS)]
        sys.stdout.write(
            f"\r  {left_burst}  {BOLD}{name_color}Hello, I'm {name}!{RESET}  {right_burst}   "
        )
        sys.stdout.flush()
        time.sleep(0.18)
    print("\n")


if __name__ == "__main__":
    os.system("")
    clear_screen()

    try:
        print(f"{BOLD}\033[96m=== PYTHON TERMINAL SHOWCASE ==={RESET}")
        your_name = input("Enter your name: ").strip() or "Alex"

        sys.stdout.write(HIDE_CURSOR)
        clear_screen()

        loading_bar()
        matrix_scramble(your_name)
        typewriter_box(your_name)
        big_ascii_banner(your_name)
        fireworks_finale(your_name)

        print(f"  {BOLD}\033[92m IT32S1 nga pala.{RESET}\n")
    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()