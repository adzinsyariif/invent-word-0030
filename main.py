# Invent a Word We Need — candidate drafting (scored against the judge brief)
# Judge criteria in order: (1) fresh word + one-line definition,
# (2) fills a real gap recognised at once, (3) definition exact in one
# reading, (4) word sayable/spellable/memorable, (5) pairing fresh.
#
# Candidate A: "doorblank" — forgetting why you entered a room.
#   Gap 9/10 (everyone has done this; English has no everyday word for it),
#   Clarity 8/10, Wordform 8/10 (plain compound, unambiguous spelling),
#   Freshness 7/10. Total 32.
# Candidate B: "cancelief" — secret relief when plans you dreaded are
#   cancelled by someone else. Gap 8/10, Clarity 8/10, Wordform 5/10
#   (cancel+relief spelling reads like a typo, pronunciation unsure),
#   Freshness 9/10. Total 30.
# Candidate C: "phantombuzz" — feeling your phone vibrate when it did not.
#   Gap 7/10 ("phantom vibration" already names it as a phrase),
#   Clarity 9/10, Wordform 6/10 (long smash of two words), Freshness 5/10.
#   Total 27.
# Candidate D: "cringereplay" — replaying an embarrassing moment at 3 a.m.
#   Gap 8/10, Clarity 7/10, Wordform 5/10 (12 letters, clunky),
#   Freshness 7/10. Total 27.
# Candidate E: "tabtangle" — anxiety from dozens of open browser tabs.
#   Gap 6/10 (niche, tech-only), Clarity 8/10, Wordform 7/10,
#   Freshness 6/10. Total 27.
#
# Winner: Candidate A "doorblank" — strongest on criterion 2 (the gap a
# reader recognises at once) while staying clean on criterion 4.
#
# Draft v1: "doorblank — forgetting why you entered a room."
# Revision 1 (criterion 3, definition exact in one reading): v1 could mean
# any forgetfulness. Add the trigger that makes it this specific moment —
# crossing the threshold — and mark the part of speech like a dictionary
# entry, so the meaning lands with nothing left to guess.
import os

# Revision 2 (criteria 2 and 5, gap recognised at once + fresh pairing):
# "as you cross" sounds gradual; the moment everyone recognises is instant —
# the blank hits on the threshold itself. "the instant you cross" names
# that exact beat, which is what makes the word worth having.
TEXT = "doorblank (n.): forgetting why you entered a room the instant you cross its threshold."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
