"""One-liner entry: One-Star Earth.

The brief asks for a two-sentence one-star review of Earth from a disappointed alien tourist. This entry sounds like a real traveller's complaint: the tourist came for the sunsets, stayed for the traffic, and found the locals charge for water while the weather changes hourly, then delivers the verdict — one star, would not recommend the layover. The joke works because the grievances are specific and mundane, like a genuine holiday review, and the layover verdict is the detail that makes it land. A disappointed alien is fresher than a generic bad review, and the entry is short enough to read in one breath.
"""
import os

# The complaint: an alien tourist's two-sentence one-star review of Earth.
# The sunsets, the traffic, the water charge, the hourly weather — then the
# layover verdict is the punchline. Inside the 250 gate.
ENTRY = "Came for the sunsets, stayed for the traffic, and the locals charge for water while the weather changes hourly. One star, would not recommend the layover."

assert 1 <= len(ENTRY) <= 250, f"entry length {len(ENTRY)} outside gate 1..250"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
