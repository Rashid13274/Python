# ═══════════════════════════════════════════════════════════════
# PROJECT 2 — Number Guessing Game
#
# NODE.JS SIMILARITY:
#   random.randint()   ≈  Math.floor(Math.random() * 100) + 1
#   while True         ≈  while(true) {}  (infinite loop)
#   break              ≈  break  (same in JS)
#   input()            ≈  readline / prompt-sync in Node
#   list.append()      ≈  array.push() in JS
#   len(list)          ≈  array.length in JS
#   enumerate()        ≈  array.entries() / .forEach((v,i) => )
#   dict               ≈  plain object {} in JS
#   time.time()        ≈  Date.now() / 1000 in JS
#
# RUN: python game.py
# ═══════════════════════════════════════════════════════════════

import random   # built-in — no install needed
import time     # for tracking how long each game takes


# ─────────────────────────────────────────────────────────────
# DIFFICULTY CONFIG
# Like a config object exported from a JS module.
# Dict maps difficulty name → settings.
# ─────────────────────────────────────────────────────────────

DIFFICULTIES: dict[str, dict] = {
    "1": {
        "name":       "Easy",
        "min":        1,
        "max":        50,
        "max_guesses": 10,
        "emoji":      "🟢",
    },
    "2": {
        "name":       "Medium",
        "min":        1,
        "max":        100,
        "max_guesses": 7,
        "emoji":      "🟡",
    },
    "3": {
        "name":       "Hard",
        "min":        1,
        "max":        200,
        "max_guesses": 5,
        "emoji":      "🔴",
    },
    "4": {
        "name":       "Insane",
        "min":        1,
        "max":        500,
        "max_guesses": 4,
        "emoji":      "💀",
    },
}


# ─────────────────────────────────────────────────────────────
# SCORE TRACKER — persists across multiple rounds
# Like a module-level state object in JS:
#   const stats = { wins: 0, losses: 0, ... }
# ─────────────────────────────────────────────────────────────

stats: dict = {
    "wins":         0,
    "losses":       0,
    "total_guesses": 0,    # sum of guesses across all games
    "best_score":   None,  # fewest guesses to win (None = not set)
    "fastest_win":  None,  # quickest win time in seconds
}


# ─────────────────────────────────────────────────────────────
# HINT ENGINE
# Returns a directional hint based on how far off the guess is.
# ─────────────────────────────────────────────────────────────

def get_hint(guess: int, secret: int, num_range: int) -> str:
    """
    Returns a hint string based on the absolute distance.
    distance / range gives a percentage — we use that for hints.

    Like a pure function in JS:
        function getHint(guess, secret, range) { ... }
    """
    distance   = abs(guess - secret)    # abs() ≈ Math.abs() in JS
    direction  = "too high ↑" if guess > secret else "too low ↓"
    percentage = distance / num_range   # how far off as a fraction

    if percentage <= 0.05:
        warmth = "🔥 Burning hot!"
    elif percentage <= 0.10:
        warmth = "🌡️  Very warm!"
    elif percentage <= 0.20:
        warmth = "☀️  Warm"
    elif percentage <= 0.40:
        warmth = "❄️  Cold"
    else:
        warmth = "🧊 Freezing!"

    return f"{direction}  {warmth}"


def get_guess_feedback(guesses: list[int], secret: int) -> str:
    """
    Show a visual of all guesses so far — arrows showing direction.
    Like mapping over an array in JS: guesses.map(g => ...)
    """
    parts = []
    for g in guesses:
        if g < secret:
            parts.append(f"{g}↑")    # too low, go up
        elif g > secret:
            parts.append(f"{g}↓")    # too high, go down
        else:
            parts.append(f"{g}✔")
    return "  Guesses: " + "  →  ".join(parts)


# ─────────────────────────────────────────────────────────────
# INPUT HELPERS
# ─────────────────────────────────────────────────────────────

def get_integer_input(prompt: str, min_val: int, max_val: int) -> int:
    """
    Keeps asking until user enters an integer in [min_val, max_val].
    Combines type-check + range-check in one reusable function.
    """
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # int() ≈ parseInt() in JS
            if min_val <= value <= max_val:
                return value
            print(f"  ✘ Must be between {min_val} and {max_val}. Try again.\n")
        except ValueError:
            # int("abc") raises ValueError — just like isNaN() check in JS
            print(f"  ✘ '{raw}' is not a whole number. Try again.\n")


# ─────────────────────────────────────────────────────────────
# CORE GAME — one round of play
# ─────────────────────────────────────────────────────────────

def play_round(difficulty: dict) -> bool:
    """
    Play ONE game round.
    Returns True if the player won, False if they ran out of guesses.

    This is a pure game function — it doesn't manage menus or stats.
    Like a standalone module you'd export in Node.js.
    """
    min_n      = difficulty["min"]
    max_n      = difficulty["max"]
    max_tries  = difficulty["max_guesses"]
    num_range  = max_n - min_n

    # Pick a secret number — random.randint(a, b) is INCLUSIVE on both ends
    # JS: Math.floor(Math.random() * (max - min + 1)) + min
    secret = random.randint(min_n, max_n)

    guesses: list[int] = []   # track all guesses — like const guesses = []
    start_time = time.time()  # like Date.now() in JS

    print(f"\n  I'm thinking of a number between {min_n} and {max_n}.")
    print(f"  You have {max_tries} guesses. Good luck!\n")

    # ── Main guess loop ───────────────────────────────────────
    while len(guesses) < max_tries:
        remaining = max_tries - len(guesses)
        guess = get_integer_input(
            f"  Guess {len(guesses)+1}/{max_tries}  ({remaining} left): ",
            min_n, max_n
        )
        guesses.append(guess)   # .append() ≈ array.push() in JS

        # ── Win condition ─────────────────────────────────────
        if guess == secret:
            elapsed   = round(time.time() - start_time, 1)
            num_tries = len(guesses)

            print(f"\n  🎉 CORRECT! The number was {secret}!")
            print(f"  ✔ Solved in {num_tries} guess{'es' if num_tries > 1 else ''}  ({elapsed}s)")

            # Update global stats
            stats["wins"]          += 1
            stats["total_guesses"] += num_tries

            # Best score = fewest guesses (lower is better)
            # None check: like if (stats.bestScore === null) in JS
            if stats["best_score"] is None or num_tries < stats["best_score"]:
                stats["best_score"] = num_tries
                print("  🏆 New best score!")

            if stats["fastest_win"] is None or elapsed < stats["fastest_win"]:
                stats["fastest_win"] = elapsed

            return True   # won

        # ── Wrong guess ───────────────────────────────────────
        hint = get_hint(guess, secret, num_range)
        print(f"  ✘ Wrong!  {hint}")
        print(get_guess_feedback(guesses, secret))

        # Warn when only 1 guess left
        if remaining == 2:
            print("  ⚠️  Last chance!\n")
        else:
            print()

    # ── Out of guesses ────────────────────────────────────────
    stats["losses"] += 1
    print(f"\n  💀 Game over! The number was {secret}.")
    return False   # lost


# ─────────────────────────────────────────────────────────────
# STATS DISPLAY
# ─────────────────────────────────────────────────────────────

def print_stats() -> None:
    """Display session statistics."""
    total   = stats["wins"] + stats["losses"]
    win_pct = (stats["wins"] / total * 100) if total > 0 else 0
    avg_g   = (stats["total_guesses"] / stats["wins"]) if stats["wins"] > 0 else 0

    print("""
┌─────────────────────────────┐
│       SESSION STATS         │""")
    print(f"│  Games played : {total:<11}│")
    print(f"│  Wins         : {stats['wins']:<11}│")
    print(f"│  Losses       : {stats['losses']:<11}│")
    print(f"│  Win rate     : {win_pct:<10.1f}%│")

    if stats["best_score"]:
        print(f"│  Best score   : {str(stats['best_score'])+' guesses':<11}│")
    if stats["fastest_win"]:
        print(f"│  Fastest win  : {str(stats['fastest_win'])+'s':<11}│")
    if stats["wins"] > 0:
        print(f"│  Avg guesses  : {avg_g:<11.1f}│")
    print("└─────────────────────────────┘")


# ─────────────────────────────────────────────────────────────
# MAIN MENU — outer game loop
# ─────────────────────────────────────────────────────────────

def main() -> None:
    """Outer menu loop — keeps running until player quits."""
    print("\n" + "═" * 35)
    print("  Number Guessing Game")
    print("═" * 35)

    while True:
        # ── Difficulty selection ──────────────────────────────
        print("\n  SELECT DIFFICULTY:")
        for key, d in DIFFICULTIES.items():
            # f-string with alignment formatting
            print(f"  {key}. {d['emoji']} {d['name']:<8} "
                  f"  {d['min']}–{d['max']}, {d['max_guesses']} guesses")

        print("  s. 📊 Stats")
        print("  q. 🚪 Quit")

        choice = input("\n  Your choice: ").strip().lower()

        if choice == "q":
            print("\n  Thanks for playing! Final stats:")
            print_stats()
            print()
            break

        if choice == "s":
            print_stats()
            continue

        if choice not in DIFFICULTIES:
            print("  ✘ Invalid choice. Pick 1-4, s, or q.")
            continue

        difficulty = DIFFICULTIES[choice]
        print(f"\n  {difficulty['emoji']} {difficulty['name']} mode selected!")

        # ── Play rounds in a loop ─────────────────────────────
        while True:
            play_round(difficulty)

            # Ask to play again on the same difficulty
            again = input("\n  Play again on same difficulty? (y/n): ").strip().lower()
            if again != "y":
                break   # go back to difficulty menu


if __name__ == "__main__":
    main()