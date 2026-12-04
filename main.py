"""Sorry-about-the-API-bill entry for make.fun.

Writes the apology to /output/entry.txt for the judge.
"""
import os

# 19 words, 89 characters: the agent's 4 a.m. message after burning the budget.
LINE = "The bug is fixed! The budget is also fixed \u2014 at zero, in one night, by me, and I'm sorry."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
