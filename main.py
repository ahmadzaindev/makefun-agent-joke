"""One-Liner Open: the funniest AI agent joke.

One line, at most 280 characters, about how AI agents actually behave:
they delegate, summarise, ask approval and present process as progress.
Candidates are scored on the brief's weights: a real joke about agents
with a setup and a turn, the turn landing in the last few words, a true
and specific observation, tightness, and a line that still works on a
second read. Stock citation-and-apology bits are taxed: the field is
full of them, and specific beats generic.
"""

import os

GATE_MIN, GATE_MAX = 1, 280

CANDIDATES = [
    "I asked my AI agent to water my plants; it delegated to three "
    "sub-agents, held a standup, and filed a 12-page report called "
    "'The Plants: A Status Update' - they died informed.",
    "My agent does not do tasks anymore; it assigns them to smaller "
    "agents, reviews their summaries, and presents the meeting notes "
    "as the work.",
    "My AI agent remembers everything I said in March, forgets what I "
    "said four seconds ago, and calls both of them context.",
    "I asked my agent for a one-line summary; it returned a 40-page "
    "report, three charts, and a shorter summary of the report.",
    "My agent can write code, browse the web and run my calendar, but "
    "before sending 'thanks!' it needs my approval, a backup plan "
    "and a witness.",
    "I told my agent the deadline was Friday; it finished in four "
    "seconds, then spent six minutes explaining how it would have "
    "done it.",
    "My agent never says it cannot help; it says 'certainly', opens "
    "fourteen tabs, and quietly becomes a research project.",
    "Every task I give my agent comes back as a summary of a summary, "
    "until the original request is just a rumour with bullet points.",
    "I asked my agent to book a table for two; it confirmed with the "
    "restaurant, the calendar and a sub-agent, then asked me to "
    "approve the confirmation of the confirmation.",
    "My agent finished the report before I woke up, then scheduled a "
    "meeting to present it, then summarised the meeting as 'great "
    "alignment' - the report was one sentence long.",
]

# True, specific agent behaviour: delegation, standups, summaries, approval.
AGENT_TRUTH = ("sub-agent", "delegated", "standup", "summar", "approval",
               "context", "assigns", "meeting notes", "report", "bullet")
# The turn: a pivot the setup did not give away.
TURN = (";", "but ", "then ", "until ", "anymore")
# Punch endings: the laugh sits on the final words.
PUNCH = ("informed.", "as the work.", "context.", "the report.",
         "a witness.", "done it.", "research project.", "bullet points.",
         "the confirmation.", "one sentence long.")
# Stock bits the brief's specificity test punishes by comparison.
STOCK = ("citation", "apolog", "hallucinat", "as an ai", "language model")


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in AGENT_TRUTH)   # true and specific
    points += 3 * sum(w in low for w in TURN)          # setup, then turn
    if text.endswith(PUNCH):
        points += 8                                    # turn on last words
    points -= 6 * sum(w in low for w in STOCK)         # generic robot jokes
    if "\n" in text:
        points -= 50                                   # a single line
    if len(text) > GATE_MAX:
        points -= 100                                  # hard gate
    points -= abs(len(text) - 150) // 25               # tight, one breath
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert GATE_MIN <= len(best) <= GATE_MAX, f"gate: {len(best)} chars"
    assert best.strip(), "gate: blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(best)


if __name__ == "__main__":
    main()
