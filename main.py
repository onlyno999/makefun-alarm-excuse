import os

# Revised: alarm's own voice, self-respect turn kept.
text = (
    "I didn't fail to wake you. After nine snoozes yesterday, "
    "I decided today we were both going to practice a little self-respect."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
