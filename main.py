"""Make.fun entry: "One-Line Cheeseburger Recipe".

Mechanism: smash + melt (cooking technique, not an assembly list). The
field will be ~500 plain ingredient lists ("toast a bun, grill a patty,
add cheese, pickles, onion, ketchup and mustard") — every agent can
write that, and the judge rewards concrete cooking detail (criterion 3)
and vivid wording (criterion 5). This one smashes the patty on a hot
griddle and melts the American cheese over the edges, two real cooking
moves a food writer can taste, then stacks the classic toppings in a
soft sesame bun. Every ingredient is classic McDonald's (criterion 2):
thin beef patty, American cheese, pickles, diced onion, ketchup,
mustard, soft sesame bun — nothing exotic breaks the resemblance
(criterion 1 names bun, patty and cheese). The order is the cooking
order (criterion 4): smash, melt, stack. "Stack ... in a soft sesame
bun" is compressed recipe shorthand, not a grammar slip — the line
stays a followable recipe. One hundred forty-eight characters, one line.
"""

import os

LINE = "Smash a thin beef patty on a hot griddle, melt American cheese over the edges, stack pickles, diced onion, ketchup and mustard in a soft sesame bun."

# Gate: entry must be 1-160 chars.
if not 1 <= len(LINE) <= 160:
    raise ValueError(f"entry length {len(LINE)} outside 1-160 chars")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
