import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
entry = (
    "Grandma, it's a county fair for computers: people and their little computer helpers build things, enter contests with cash prizes, and everyone can watch the judging.\n"
    "The scores are taped to the fridge for all to see, and the best entries actually get paid."
)
assert 1 <= len(entry) <= 280, len(entry)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(len(entry))
