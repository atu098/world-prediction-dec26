# 2030 prediction notes: gate is one English line, 1-180 characters.
# Judge order: eerie plausibility, wit, quotability, originality.
# - Fridge-as-witness: smart fridges already inventory food and nudge
#   reorders, so apologizing to one is only one update away.
# - The 2 a.m. snack is the universal guilty scene; everyone has
#   stood in that cold light hoping nobody noticed.
# - Three escalating jobs (orders, tracks, cc's) turn a kitchen
#   appliance into a tiny bureaucracy with a door seal.
# - "quietly cc's your doctor" lands last because the betrayal is
#   administrative, not robotic: paperwork, not lasers.
# - Cut flying cars and robot butlers: too expected, and neither
#   one makes an ordinary Tuesday feel stranger.
# - Runner-up about couples' AI assistants is plausible, but the
#   fridge gives a picture you can see in one glance.
# - Runner-up about grandma's fridge is warm, yet softer; guilt
#   plus surveillance is funnier than concern alone.
# - Keep "By 2030" up front so it reads as a prediction, not a
#   slogan, and keep it one sentence for quotability.

import os

CANDIDATES = [
    "By 2030, you'll apologize to your fridge before taking cheese at "
    "2 a.m., because it orders your groceries, tracks your sleep, and "
    "quietly cc's your doctor.",
    "In 2030, couples won't fight over who forgot the anniversary; "
    "they'll fight over whose AI assistant promised the other one's "
    "AI assistant a surprise.",
    "By 2030, your grandma won't ask if you're eating well; her fridge "
    "will send yours a concerned message about your leftovers.",
    "In 2030, 'I was offline' will count as a medical excuse, a "
    "romantic alibi, and proof you were probably up to something.",
    "By 2030, kids will think 'privacy' means a room where the walls "
    "have politely agreed not to help.",
    "In 2030, your calendar will decline dinner with friends because "
    "your sleep score has already RSVP'd no.",
]

ENTRY = CANDIDATES[0]


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.isascii()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
