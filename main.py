import os

# One unpopular food opinion, one line, ready to start an argument.
ENTRY = "Pineapple on pizza isn't the crime; the real crime is grown adults drowning a good steak in ketchup and calling it taste."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
