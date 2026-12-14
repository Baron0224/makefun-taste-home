#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick. (Round 3 revision.)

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

Round 1 retrospective: the scallion-oil-noodles line ("sizzle
the scallions over low heat for 8 minutes until dark, crisp
and sweet, then Grandpa claims the darkest bits as pay for
supervising") ranked 1398/3685 with a 53.2% judge win rate --
barely above median. Diagnosis: the dish is unfamiliar to
much of a broad judge pool, "dark" scallions can read as
burnt rather than appetizing, the sensory words arrive after
a long setup, and "pay for supervising" asserts a supervising
role the trick never shows, so the smile is gentle.

Round 2 retrospective: the lasagna line ("let the bubbling
golden cheese rest for 15 minutes before cutting, then Dad
cuts in at minute five and blames the cheese when his slice
slides apart") ranked 2240/4655 with a 42.7% win rate -- it
REGRESSED below round 1. Diagnosis: a passive rest is a weak
cook-tonight pull (nothing sizzles, nothing is actively
done), lasagna-plus-rest is a common pairing judges skim
past, and the impatience gag is mild -- Dad cutting early is
a shrug, not a punch. Round 3 therefore requires: an ACTIVE
pan move with a sound word inside the first ~35 characters,
a universally pictured dish that is neither lasagna nor
scallion noodles, and a family turn mechanically caused by
the trick's product, ending on a punchier final image than
"slides apart". Vague filler stays banned (delicious / yummy
/ amazing / perfect / nostalgia / secret ingredient / cook
with love).

Candidates considered (scored /10 against the 5 criteria
plus the round-2 regression diagnosis: active front-loaded
move, non-lasagna universal dish, trick-caused turn):
- "Quesadillas taste like home if you sizzle cheese around
  the tortilla for 1 minute till it crisps into a skirt,
  then my sister snaps it off and eats it like dinner
  started without us." (8.5/10): sizzle lands at the front
  and the skirt exists only because of the trick, so
  snapping it off is mechanically caused (criteria 2, 3, 4);
  it loses because "skirt" takes a beat to picture, the
  cheese-skirt hack is widely circulated so judges may feel
  they have seen it, and the line runs at the word cap with
  no room to breathe (criterion 5).
- "Meatballs taste like home if you sizzle them in olive
  oil for 3 minutes a side till the crust browns, then
  Grandma steals the crispiest one from the pan and calls
  it quality control." (8/10): sizzle is front-loaded and
  the stolen meatball is the crust the trick makes
  (criteria 2, 3, 4); it loses on the ending -- "quality
  control" is a familiar, gentle beat, closer to round 2's
  mild gag than to a punch (criterion 3).
- "Grilled cheese tastes like home if you fry mayo-smeared
  bread in a sizzling pan for 2 minutes till the crust
  crackles, then Dad knocks on his sandwich to hear it
  sound done." (8/10): the mayo fry is one surprising
  doable move and knocking to hear the crust grows out of
  it (criteria 3, 4); it loses because the long dish name
  pushes "sizzling" to mid-line, missing the round-3
  front-load requirement, and the knock is a quiet smile
  fast pairwise judging can skim (criteria 2, 3).
- "Tomato soup tastes like home if you broil a spoon of
  cheese on top for 2 minutes till it bubbles and blisters,
  then Dad cracks the crust and steals the first spoonful
  off Mom's bowl." (7.5/10): broiling is active and
  bubbling/blisters carry criterion 2; it loses because
  crack-then-steal is two beats after the trick rather
  than one caused turn, and stealing from Mom's bowl is
  mild (criterion 3).
- "Roast potatoes taste like home if you shake the drained
  chunks for 10 seconds to rough up their edges, then
  roast them in sizzling oil till they crackle and my
  brother hunts the crispiest one like it owes him money."
  (7.5/10): rough edges mechanically create the extra-crisp
  pieces the brother hunts (criterion 3); it loses because
  the sizzle arrives in the second half and shake-then-
  roast reads as two steps (criteria 2, 4) -- the same
  late-sensory flaw as round 1.
- "Pancakes taste like home if you sizzle the batter in
  butter for 2 minutes till bubbles pop, then Dad flips
  his at the first bubble and folds it like a taco."
  (7.5/10): sizzle and butter are front-loaded and the
  bubble cue is one measured move (criteria 2, 4); it
  loses because the turn is another impatience gag --
  flipping early -- which is the exact shape that
  regressed in round 2 (criterion 3).
- "French toast tastes like home if you soak the bread for
  20 seconds a side and sizzle it in butter till the edges
  crisp, then Dad eats everyone's crusts off their plates
  like a cleanup crew." (7/10): crisp edges carry
  criterion 2; it loses because soaking is a passive first
  move (the round-2 flaw), soak-then-sizzle is two steps,
  and eating crusts is only loosely caused by the trick
  (criteria 3, 4).
- "Scrambled eggs taste like home if you pull the buttery
  pan off the heat 30 seconds early while they're still
  glossy and steaming, then my brother pokes his pile,
  says they're not done, and watches them set up on his
  plate." (7/10): glossy/steaming sit early and the
  residual-heat payoff is tight (criteria 2, 3, 4); it
  loses on appetite punch -- soft eggs picture less
  hungrily than crackling rice -- and the payoff is
  subtle at pairwise speed (criterion 2).
- "Garlic bread tastes like home if you broil the buttered
  slices for 2 minutes till the garlic sizzles and the
  edges crisp, then Dad drifts in with his plate before
  anyone calls him." (7/10): sizzles/crisp carry criterion
  2 and the smell mechanically summons Dad (criterion 3);
  it loses because smell-brings-family-to-the-kitchen is
  a familiar observation with a mild smile (criterion 3).
- "Popcorn tastes like home if you shake the pot over
  sizzling butter every 10 seconds till the pops slow,
  then Dad shakes his bowl at the table like the pot
  taught him rhythm." (6.5/10): sizzling butter is early
  (criterion 2); it loses because the table-shaking turn
  is bolted onto the trick's motion rather than caused
  by its product, and popcorn is a snack, not a home
  dinner picture (criteria 1, 3).
- "Chicken soup tastes like home if you squeeze half a
  lemon in at the end and let it steam for 2 minutes,
  then Mom tastes it and adds her own squeeze like yours
  was a rough draft." (6/10): the lemon squeeze is one
  concrete move (criterion 4); it loses because there is
  no sound or smell in the opening -- steam arrives late
  and thin -- so the cook-tonight pull is weak
  (criterion 2), repeating round 1's late-sensory flaw.
- "Baked pasta tastes like home if you broil the top for
  2 minutes till the cheese bubbles and the edges crisp,
  then Dad claims the corner scoop like it was reserved
  for him." (6/10): bubbling cheese is appetizing
  (criterion 2); it loses because baked pasta sits next
  to lasagna in judges' minds -- the skim risk that hurt
  round 2 -- and "reserved for him" is a mild smile
  (criterion 3).
- WINNER (9/10, round 3): "Fried rice tastes like home if
  you sizzle the rice pressed flat for 2 minutes till the
  bottom crackles, then my brother scrapes up the crispy
  sheet and eats it like a cracker." The dish is named in
  the first two words and every judge can picture it
  (criterion 1); "sizzle" lands at character 35, inside
  the first ~35 characters, and crackles/crispy complete a
  three-word sensory arc (criterion 2); the trick is ONE
  active pan move with a measure -- press the rice flat
  and sizzle it for 2 minutes (criterion 4); and the turn
  is mechanically caused by the trick's product: pressing
  flat is exactly what fuses the bottom into one crispy
  sheet, so the brother scraping it up and eating it like
  a cracker could not happen without the trick, and the
  line ends on that cracker image instead of a shrug
  (criterion 3). Against the round-2 diagnosis: the move
  is active sizzling, not a passive rest; fried rice is
  universal and neither lasagna nor scallion noodles; and
  the turn is greedy theft of the trick's product, not
  mild impatience. 175 chars, 33 words, one spoken
  sentence (criterion 5).

Writes the winning line to /output/entry.txt (OUTPUT_DIR env
override is supported for local testing; default is /output).
"""

import os
import re

LINE = (
    "Fried rice tastes like home if you sizzle the rice "
    "pressed flat for 2 minutes till the bottom crackles, "
    "then my brother scrapes up the crispy sheet and eats "
    "it like a cracker."
)

MIN_CHARS = 120  # gate allows 1..200; stricter for criteria 1-3
MAX_CHARS = 190
MAX_WORDS = 34  # one natural utterance (criterion 5)

DISH = "fried rice"  # criterion 1: dish named first
# Criterion 2: at least two distinct sensory words must
# appear, at least one in the first half of the line.
SENSORY = (
    "sizzle", "sizzling", "steam", "steaming", "crisp", "crispy",
    "butter", "buttery", "crust", "blister", "glossy", "crackle",
    "crackles", "fragrant", "smoking", "bubbling", "golden",
)
# Criterion 4: the trick is pressing the rice flat in the pan.
TRICK_PHRASES = ("pressed flat", "press flat", "press it flat")
MEASURE = re.compile(
    r"\d+\s*(?:minutes?|seconds?|tablespoons?|teaspoons?|spoonfuls?)", re.I
)
# Criterion 3: a family member must carry the turn.
FAMILY = re.compile(
    r"\b(?:grandpa|grandma|dad|mom|mother|father|sister|brother)\b", re.I
)
HOME_PHRASE = re.compile(r"\btastes? like home\b", re.I)
# Vague filler banned by the retrospectives (criteria 2 and 4).
VAGUE = re.compile(
    r"cook with love|made with love|secret ingredient|delicious|"
    r"yummy|amazing|perfect|nostalgia|"
    r"just like (?:grandma|mom|mother|dad|father) used to make",
    re.I,
)
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
# Winner mechanism: the causal chain words of THIS line.
# Sizzle + press makes the bottom crackle into one sheet;
# the brother scrapes that sheet up and eats it like a
# cracker. Every link must be present, in this order:
# trick before product before turn.
CHAIN = (
    "sizzle", "pressed flat", "2 minutes", "crackles",
    "brother", "scrapes", "crispy sheet", "like a cracker",
)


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
    if not lower.startswith(DISH):
        raise ValueError("must name the dish 'fried rice' first (criterion 1)")
    if not HOME_PHRASE.search(text):
        raise ValueError("must say the trick makes it taste like home (criterion 1)")
    sensory_hits = [w for w in SENSORY if re.search(rf"\b{w}\b", lower)]
    if len(sensory_hits) < 2:
        raise ValueError(
            f"need >=2 sensory words for criterion 2, found {sensory_hits}"
        )
    first_half = lower[: len(lower) // 2]
    if not any(re.search(rf"\b{w}\b", first_half) for w in SENSORY):
        raise ValueError("sensory image must appear in the first half (criterion 2)")
    # Round 3 revision: first-half is not enough -- round 2's
    # passive opening regressed, so the first sensory word
    # (the active pan sound) must land within the first 40
    # characters. The winner's "sizzle" sits at index 35.
    first_sensory = min(
        (m.start() for w in SENSORY for m in re.finditer(rf"\b{w}\b", lower)),
        default=None,
    )
    if first_sensory is None or first_sensory > 40:
        raise ValueError(
            f"first sensory word at {first_sensory}, must be <=40 (criterion 2)"
        )
    if not any(phrase in lower for phrase in TRICK_PHRASES):
        raise ValueError("trick must be pressing the rice flat (criterion 4)")
    if not MEASURE.search(text):
        raise ValueError("trick needs a measured time/amount (criterion 4)")
    if not FAMILY.search(text):
        raise ValueError("family turn needs a family member (criterion 3)")
    if not text.endswith("like a cracker."):
        raise ValueError("must land on 'like a cracker.' (criterion 3)")
    # Winner mechanism: every causal link must be present AND
    # in causal order -- the trick (sizzle, pressed flat,
    # 2 minutes) must come before its product (crackles,
    # crispy sheet) and before the turn it causes (brother
    # scrapes, eats it like a cracker). Presence alone would
    # let a scrambled line pass.
    positions = []
    for link in CHAIN:
        idx = lower.find(link)
        if idx < 0:
            raise ValueError(f"causal chain link missing: {link!r}")
        positions.append(idx)
    if positions != sorted(positions) or len(set(positions)) != len(positions):
        raise ValueError(
            f"causal chain out of order: {list(zip(CHAIN, positions))}"
        )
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
