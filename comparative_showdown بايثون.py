"""Comparative Showdown - Unit 3, Lesson 4 (Comparative Forms)
Run:  python comparative_showdown.py
Only needs Python 3 (no extra libraries).
"""
import random

LEVELS = {
    1: "Level 1: Adjectives",
    2: "Level 2: Adverbs",
    3: "Level 3: as ... as and nouns",
    4: "Level 4: Fix the mistake",
}

# (level, question, correct, wrong1, wrong2, explanation)
QUESTIONS = [
    (1, "Stores in the mall are ___ than online shops. (cheap)", "cheaper", "more cheap", "cheapest", "One syllable: add -er."),
    (1, "My classroom is ___ than the library. (big)", "bigger", "biger", "more big", "One vowel + one consonant: double the consonant, then add -er."),
    (1, "Today's weather is ___ than yesterday's. (nice)", "nicer", "nicier", "more nice", "Ends in -e: add only -r."),
    (1, "Studying in the morning is ___ than studying at night. (easy)", "easier", "more easy", "easyer", "Ends in -y: change y to i, then add -er."),
    (1, "Memes are ___ than newspapers among teenagers. (popular)", "more popular", "populer", "popularer", "Three syllables: use more + adjective."),
    (1, "Is winter in Bahrain ___ than summer? (cool)", "cooler", "more cool", "coolest", "One syllable: add -er."),
    (1, "This exam is ___ than the last one. (difficult)", "more difficult", "difficulter", "more difficulter", "Long adjective: more + adjective + than."),
    (1, "My new phone is ___ than my old one. (good)", "better", "gooder", "more good", "Irregular: good -> better."),
    (2, "She writes ___ than I do. (carefully)", "more carefully", "carefuller", "more careful", "Adverbs ending in -ly use more / less."),
    (2, "He studies ___ than his brother. (hard)", "harder", "more hard", "more hardly", "Hard is an adverb with the same form as the adjective: add -er."),
    (2, "My brother drives ___ than my father. (fast)", "faster", "more fast", "more fastly", "Fast has no -ly, so add -er."),
    (2, "Memes are shared ___ than other kinds of humour. (easily)", "more easily", "easilier", "more easy", "Easily ends in -ly: more easily."),
    (2, "She sings ___ than me. (well)", "better", "weller", "more well", "Irregular: well -> better."),
    (2, "We left ___ than the others. (early)", "earlier", "more early", "more earlyer", "Early has no -ly, so add -er (y changes to i)."),
    (2, "Younger people watch memes ___ than their parents. (frequently)", "more frequently", "frequenter", "more frequent", "Frequently ends in -ly: more frequently."),
    (3, "Surreal humour is as ___ as slapstick humour. (popular)", "popular", "more popular", "popularer", "With as ... as, use the basic form."),
    (3, "I don't know as ___ jokes as my friend does.", "many", "much", "more", "Jokes are countable: as many ... as."),
    (3, "We have as ___ time as we did last week.", "much", "many", "more", "Time is uncountable: as much ... as."),
    (3, "She knows ___ jokes than I do.", "more", "as many", "jokier", "For nouns use more + noun + than."),
    (3, "Online shopping is not as ___ as I thought. (cheap)", "cheap", "cheaper", "more cheap", "With as ... as, never add -er or more."),
    (4, "Choose the correct sentence.", "Maths is harder than English.", "Maths is more harder than English.", "Maths is hardest than English.", "Use -er or more, never both."),
    (4, "Choose the correct sentence.", "She is as tall as her sister.", "She is as taller as her sister.", "She is as more tall as her sister.", "With as ... as, use the basic form."),
    (4, "Choose the correct sentence.", "He drives more carefully than me.", "He drives more careful than me.", "He drives carefuller than me.", "A verb needs an adverb: carefully."),
    (4, "Choose the correct sentence.", "I have more jokes than you.", "I have more jokes that you.", "I have more jokes as you.", "Use than to show a difference."),
    (4, "Choose the correct sentence.", "My phone is faster than yours.", "My phone is fast than yours.", "My phone is more fast than yours.", "Add -er to fast, then use than."),
]


def ask(number, total, item):
    level, question, correct, w1, w2, why = item
    options = [correct, w1, w2]
    random.shuffle(options)
    print(f"\n[{LEVELS[level]}]  Question {number} of {total}")
    print(question.replace("___", "_____"))
    for letter, text in zip("ABC", options):
        print(f"  {letter}) {text}")
    while True:
        pick = input("Your answer (A/B/C): ").strip().upper()
        if pick in ("A", "B", "C"):
            break
        print("Please type A, B or C.")
    chosen = options["ABC".index(pick)]
    ok = chosen == correct
    print("Correct!" if ok else f"Not quite. The answer is: {correct}")
    print("Tip:", why)
    return ok


def main():
    print("=== Comparative Showdown ===")
    name = input("Your name: ").strip() or "Student"
    score = streak = right = 0
    missed = []
    total = len(QUESTIONS)

    for n, item in enumerate(QUESTIONS, 1):
        if ask(n, total, item):
            right += 1
            streak += 1
            score += 10 + (5 if streak >= 3 else 0)
            if streak >= 3:
                print(f"Streak x{streak}! Bonus points!")
        else:
            streak = 0
            missed.append(item)
        print(f"Score: {score}")

    pct = round(right / total * 100)
    stars = 3 if pct >= 90 else 2 if pct >= 70 else 1 if pct >= 50 else 0
    print("\n" + "=" * 32)
    print(f"{name}: {right} / {total}  ({pct}%)  {score} points")
    print("Stars:", "*" * stars + "-" * (3 - stars))
    if missed:
        print("\nReview your mistakes:")
        for _, q, correct, *_ in missed:
            print(f" - {q.replace('___', '...')}  ->  {correct}")


if __name__ == "__main__":
    main()
