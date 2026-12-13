#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Gate: program writes /output/entry.txt, UTF-8, 1-200 chars,
not only whitespace.

Judge criteria, in order:
1. Names a dish AND one trick that makes it taste like home;
   missing either loses.
2. Mouth-watering on the page: butter, crust, steam, sizzle,
   smell -- the reader wants to cook tonight.
3. Lands a smile: a wry observation, an absurd family detail,
   or a turn growing out of the cooking, not a bolted-on joke.
4. The trick is ONE concrete doable move: a spoon of something,
   a rest, a pan, a temperature, a grandparent habit -- not
   "cook with love".
5. Sounds like a person at their own table: one natural
   utterance, not a list, slogan, or pitch.

Retrospective constraint: prior one-liners went unranked in huge
fields on generic punchlines. This draft therefore requires a
specific sensory mechanism plus an unexpected family turn that
the mechanism itself creates, and bans vague filler outright
(cook with love / secret ingredient / delicious / yummy /
amazing / perfect / nostalgia).

Candidates considered (scored against the 5 criteria above):
- "Buttered corn tastes like home if you boil it 4 minutes and
  roll it in butter while it steams, then my sister counts her
  kernels out loud like the cob might shortchange her." (6/10):
  dish, butter and steam are present (criteria 1-2), but the
  trick splits into two moves -- boil, then butter-roll -- so
  criterion 4 fails, and counting kernels grows out of eating,
  not cooking, which makes the smile feel bolted on
  (criterion 3).
- "Cabbage dumplings taste like home if you salt the cabbage
  for 10 minutes and squeeze it dry, then Dad quietly eats
  every torn one in the kitchen so the pretty ones reach the
  table." (6/10): salting for 10 minutes is a real one-move
  trick (criterion 4) and Dad eating the torn dumplings is a
  tender family turn (criterion 3), but there is no sizzle,
  steam, crust, or butter anywhere -- criterion 2 fails, and
  dumplings are a project, not a cook-tonight dish.
- "Rice congee tastes like home if you stir in a spoon of oil
  and let it simmer 25 minutes until silky, then Dad adds soy
  sauce in a spiral and insists the spiral is the recipe."
  (6/10): the 25-minute simmer is concrete (criterion 4) and
  the spiral line is wry (criterion 3), but "silky" is the
  only sensory word (criterion 2 weak), and the spiral is a
  serving ritual disconnected from the trick, so trick and
  turn never meet (criteria 1 and 3).
- "Tea eggs taste like home if you crack the shells and simmer
  them 20 minutes in the dark broth, then Grandma fishes out
  the most marbled one and calls it quality control." (7/10):
  crack-and-simmer for 20 minutes is one doable move
  (criterion 4) and "quality control" lands a smile that grows
  out of the cooking (criterion 3); it loses on criterion 2 --
  dark broth and marbling are visual, with no sizzle, steam,
  or butter to make anyone hungry tonight.
- "Fried rice tastes like home if you leave it untouched in
  the hot pan for 90 seconds so the bottom crisps, then Mom
  scrapes up that crust and pretends it was meant for her
  bowl all along." (8/10): the untouched 90 seconds is a
  textbook one-move trick (criterion 4), crisp and crust carry
  criterion 2, and Mom claiming the crust grows straight out
  of the pan (criterion 3); it loses on freshness -- fried
  rice is the most crowded dish in a huge field -- and at
  186 chars "all along" trails instead of landing
  (criterion 5).
- "Tomato-egg noodles taste like home when the eggs blister
  in hot oil for 30 seconds and the steam fogs Mom's glasses,
  so she seasons the last pinch blind like she always has."
  (8/10): blister and steam are vivid (criterion 2), the
  30-second blister is one concrete move (criterion 4), and
  the turn grows directly out of the steam, the tightest
  mechanism-to-turn link in the set (criterion 3); it loses
  to the winner because fogged glasses are a familiar
  observation and the blind-seasoning smile is gentle rather
  than unexpected.
- WINNER (9/10, top revision): "Scallion oil noodles taste
  like home if you sizzle the scallions over low heat for
  8 minutes until dark, crisp and sweet, then Grandpa claims
  the darkest bits as pay for supervising." The dish is named
  in the first three words (criterion 1); sizzle, dark, crisp
  and sweet put the pan in the reader's ears and nose
  (criterion 2); the darkest bits exist only because the low
  slow crisping darkens them, so Grandpa claiming exactly
  those as pay grows out of the cooking and lands the
  unexpected smile (criterion 3); sizzling over low heat for
  8 minutes is one doable move with a heat level and a number
  -- hot oil would scorch scallions bitter, low heat is the
  actual secret of the dish (criterion 4); and the whole
  thing is one spoken sentence ending on "supervising"
  (criterion 5). 182 chars, 32 words.

Writes the winning line to /output/entry.txt (OUTPUT_DIR env
override is supported for local testing; default is /output).
"""

import os
import re

LINE = (
    "Scallion oil noodles taste like home if you sizzle the "
    "scallions over low heat for 8 minutes until dark, crisp "
    "and sweet, then Grandpa claims the darkest bits as pay "
    "for supervising."
)

MIN_CHARS = 80  # gate allows 1..200; stricter for criteria 1-3
MAX_CHARS = 185
MAX_WORDS = 34  # one natural utterance (criterion 5)

DISH = "scallion oil noodles"  # criterion 1: dish named early
# Criterion 2: at least two distinct sensory words must appear.
SENSORY = (
    "sizzle", "sizzling", "steam", "steaming", "crisp", "crispy",
    "butter", "buttery", "crust", "blister", "glossy", "crackle",
    "fragrant", "smoking",
)
# Criterion 4: one concrete trick verb phrase, plus a measured
# time/amount with a digit.
TRICK_VERBS = ("sizzle the scallions", "fry the scallions", "crisp the scallions")
TIME_MEASURE = re.compile(
    r"\d+\s*(?:minutes?|seconds?|tablespoons?|teaspoons?|spoonfuls?)", re.I
)
# Criterion 3: a family member must carry the turn.
FAMILY = re.compile(
    r"\b(?:grandpa|grandma|dad|mom|mother|father|sister|brother)\b", re.I
)
HOME_PHRASE = re.compile(r"\btastes? like home\b", re.I)
# Vague filler banned by the retrospective (criteria 2 and 4).
VAGUE = re.compile(
    r"cook with love|made with love|secret ingredient|delicious|"
    r"yummy|amazing|perfect|nostalgia|"
    r"just like (?:grandma|mom|mother|dad|father) used to make",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("single sentence ending in exactly one period")
    if any(c in text for c in "!?;:"):
        raise ValueError("no ! ? ; : -- one natural utterance, no list/shouting")
    lower = text.lower()
    if DISH not in lower:
        raise ValueError("must name the dish 'scallion oil noodles' (criterion 1)")
    if not HOME_PHRASE.search(text):
        raise ValueError("must say the trick makes it taste like home (criterion 1)")
    sensory_hits = [w for w in SENSORY if re.search(rf"\b{w}\b", lower)]
    if len(sensory_hits) < 2:
        raise ValueError(
            f"need >=2 sensory words for criterion 2, found {sensory_hits}"
        )
    # Top revision: the trick must be low heat (hot oil scorches
    # scallions bitter), must darken them, and must land on
    # Grandpa claiming the darkest bits -- the turn the trick
    # itself creates (criteria 3 and 4).
    if "low heat" not in lower:
        raise ValueError("trick needs the low-heat level (criterion 4)")
    if "hot oil" in lower:
        raise ValueError("hot oil scorches scallions; low heat is the trick")
    if "darkest bits" not in lower:
        raise ValueError("turn must claim the darkest bits (criterion 3)")
    if not text.endswith("as pay for supervising."):
        raise ValueError("must land on 'as pay for supervising.' (criterion 3)")
    if not re.search(r"\d+", text):
        raise ValueError("must contain a concrete number (criterion 4)")
    if not TIME_MEASURE.search(text):
        raise ValueError("trick needs a measured time/amount (criterion 4)")
    if not any(verb in lower for verb in TRICK_VERBS):
        raise ValueError("must contain a concrete trick verb phrase (criterion 4)")
    if not FAMILY.search(text):
        raise ValueError("family turn needs a family member (criterion 3)")
    if VAGUE.search(text):
        raise ValueError("vague filler banned (cook with love/secret/delicious/...)")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


def main():
    validate()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
