from datetime import datetime
from typing import Dict, List, Tuple

MOODS: Dict[str, Tuple[str, List[str]]] = {
    "happy": ("😊 Happy", [
        "Write one thing you're grateful for ✍️",
        "Share your joy with someone 🤝"
    ]),
    "content": ("🙂 Content", [
        "Enjoy a small activity you love 🍵",
        "Note one small success from today ✅"
    ]),
    "excited": ("🤩 Excited", [
        "Start a creative task ✨",
        "Write one next-step to keep momentum 📝"
    ]),
    "calm": ("😌 Calm", [
        "Sit quietly and breathe 🌿",
        "Record what helped you feel calm 📔"
    ]),
    "relaxed": ("🛀 Relaxed", [
        "Spend 10 minutes on a hobby 📚",
        "Try a quick relaxation exercise"
    ]),
    "sad": ("😢 Sad", [
        "Allow yourself a pause 🧸",
        "Do one supportive thing like rest or journal ☎️"
    ]),
    "lonely": ("😔 Lonely", [
        "Message someone you trust 💬",
        "Join an online or local group 🌐"
    ]),
    "anxious": ("😰 Anxious", [
        "Try 4-4-4 breathing 🫥",
        "Use grounding techniques"
    ]),
    "stressed": ("😓 Stressed", [
        "Break tasks into tiny steps 🧩",
        "Stretch and drink water 💧"
    ]),
    "overwhelmed": ("😵 Overwhelmed", [
        "Do a quick brain dump 🧾",
        "Complete one tiny action"
    ]),
    "angry": ("😡 Angry", [
        "Step away for 2 minutes 🚶",
        "Express anger safely"
    ]),
    "frustrated": ("😤 Frustrated", [
        "Find one small win 🔧",
        "Take a short break 🎧"
    ]),
    "bored": ("😐 Bored", [
        "Try something new for 10 minutes 🖍️",
        "Set a small challenge ⏱️"
    ]),
    "curious": ("🤔 Curious", [
        "Read or watch something short 🔎",
        "Write three follow-up questions"
    ]),
    "hopeful": ("🌈 Hopeful", [
        "Write one hopeful thought ✨",
        "Plan a small step forward"
    ]),
    "guilty": ("😔 Guilty", [
        "Identify what you can fix 💬",
        "Practice self-forgiveness"
    ]),
    "proud": ("🏅 Proud", [
        "Celebrate your win 🎉",
        "Treat yourself"
    ]),
    "jealous": ("😒 Jealous", [
        "Turn the feeling into a goal 🎯",
        "Practice gratitude"
    ]),
    "nostalgic": ("🪶 Nostalgic", [
        "Look at a memory 📷",
        "Write a note to future-you"
    ]),
    "confused": ("😕 Confused", [
        "List the unknowns 🔍",
        "Talk your thoughts out loud"
    ]),
    "optimistic": ("😃 Optimistic", [
        "Test your positive idea 🧪",
        "Share it with someone"
    ]),
    "pessimistic": ("☁️ Pessimistic", [
        "List evidence for and against 🧠",
        "Do a micro-action"
    ]),
    "embarrassed": ("😳 Embarrassed", [
        "Remember it fades 🤭",
        "Apologize or reframe if needed"
    ]),
    "relieved": ("😮‍💨 Relieved", [
        "Take a deep breath",
        "Remember what reduced stress"
    ]),
    "surprised": ("😲 Surprised", [
        "Reflect whether it was good or bad",
        "Share the story"
    ]),
    "inspired": ("💡 Inspired", [
        "Start a 5-minute prototype ✍️",
        "Capture your thought immediately"
    ]),
    "apathetic": ("😶‍🌫️ Apathetic", [
        "Start one 2-minute task ⏲️",
        "Allow yourself rest"
    ]),
    "fearful": ("😨 Fearful", [
        "Name the fear 🛡️",
        "Try cold water on wrists or slow breaths"
    ]),
    "peaceful": ("🕊️ Peaceful", [
        "Write a gratitude list 🙏",
        "Repeat whatever brought peace"
    ]),
    "playful": ("😜 Playful", [
        "Do a silly 1-minute dance 🎭",
        "Play a quick game"
    ]),
    "romantic": ("🥰 Romantic", [
        "Send a kind message 💌",
        "Plan a small romantic gesture"
    ]),
    "reluctant": ("🤐 Reluctant", [
        "Ask what's holding you back",
        "Try a 1-minute version of the task"
    ])
}

MOOD_KEYS: List[str] = sorted(MOODS.keys())


def print_banner() -> None:
    banner = """
╔════════════════════════════════════════════════════════╗
║            Mood Checker Game — Friendly Support         ║
╠════════════════════════════════════════════════════════╣
"""
    print(banner.strip())
    print("Find your mood and take small positive actions. ✨\n")


def show_menu() -> None:
    print("Main Menu:")
    print("  1) Select mood from list")
    print("  2) Quick mood quiz")
    print("  3) View mood journal")
    print("  4) Exit\n")


def list_moods() -> None:
    print("\nAvailable moods:")
    for i, key in enumerate(MOOD_KEYS, 1):
        print(f"  {i:2}) {MOODS[key][0]}")
    print()


def get_mood_by_number(num: int) -> str:
    if 1 <= num <= len(MOOD_KEYS):
        return MOOD_KEYS[num - 1]
    raise ValueError("Invalid mood number")


def show_mood_info(mood_key: str) -> None:
    label, suggestions = MOODS[mood_key]
    print(f"\nYou selected: {label}")
    print("-" * 48)
    empath = generate_empathy(mood_key)
    print(f"  {empath}\n")
    print("Suggestions:")
    for s in suggestions:
        print(f"  • {s}")
    print("-" * 48)

    if input("\nSave this mood to your journal? (y/n): ").strip().lower() == "y":
        note = input("Add a short note (optional): ").strip()
        save_mood_entry(mood_key, note)
        print("Saved ✅\n")
    else:
        print("Not saved.\n")


def generate_empathy(mood_key: str) -> str:
    empathies = {
        "sad": "I'm sorry you're feeling sad. You're not alone 💙",
        "anxious": "Take a slow breath. You're doing better than you think 🌬️",
        "happy": "Love that! Enjoy the positive energy ✨",
        "angry": "It's okay to feel angry. You're safe. 🔒",
        "excited": "Great energy! Use it wisely ⚡",
        "calm": "Enjoy this peaceful moment 🕊️"
    }
    return empathies.get(mood_key, "Thanks for sharing. Let's take a small step together 🤝")


def save_mood_entry(mood_key: str, note: str = "") -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"{timestamp} | {MOODS[mood_key][0]} | {note}\n"
    with open("mood_log.txt", "a", encoding="utf-8") as f:
        f.write(entry)


def view_journal() -> None:
    print("\nMood Journal:\n" + "-" * 48)
    try:
        with open("mood_log.txt", "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                print("Journal is empty 📝\n")
            else:
                print(content + "\n")
    except FileNotFoundError:
        print("Journal not found. Save a mood first.\n")


def quick_quiz() -> None:
    print("\nQuick Mood Quiz")
    questions = [
        ("Energy level:", ["Low", "Okay", "High", "Unstable"]),
        ("Your thoughts:", ["Quiet", "Worried", "Focused", "Reflective"]),
        ("You prefer:", ["Be alone", "Talk to someone", "Do something fun", "Plan or organize"]),
        ("Your day feels:", ["Predictable", "Some surprises", "Busy", "Chaotic"])
    ]
    answers = []
    for q, opts in questions:
        print("\n" + q)
        for i, o in enumerate(opts, 1):
            print(f"  {i}) {o}")
        while True:
            try:
                c = int(input("Choose (1-4): ").strip())
                if 1 <= c <= 4:
                    answers.append(c)
                    break
            except:
                pass
            print("Enter a number 1-4.")

    score = sum(answers)
    if score <= 6:
        likely = "sad"
    elif 7 <= score <= 9:
        likely = "anxious"
    elif 10 <= score <= 11:
        likely = "content"
    else:
        likely = "excited"

    print(f"\nYou might be: {MOODS[likely][0]}")
    show_mood_info(likely)


def main_loop() -> None:
    print_banner()
    while True:
        show_menu()
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            list_moods()
            try:
                mood_key = get_mood_by_number(int(input("Enter mood number: ").strip()))
                show_mood_info(mood_key)
            except:
                print("Invalid selection.\n")
        elif choice == "2":
            quick_quiz()
        elif choice == "3":
            view_journal()
        elif choice == "4":
            print("\nTake care 🌟")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\nSession ended ❤️")
