import os

# One Line, One Whole Story — a complete tiny story in one sentence.
# Tomas saves a rose each morning for the woman who never buys one;
# the turn: when she finally arrives, she is the judge who sentenced him,
# so the rose — and the whole sentence — means something else at the end.
STORY = "Every morning, Tomas sold roses outside the courthouse and saved one for the woman who never bought it; when she finally arrived, he handed it to the judge who had sentenced him."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(STORY)
