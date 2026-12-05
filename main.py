import os

# Writes one poem to /output/entry.txt.
POEM = """What the Rice Cooker Kept

I typed it by the sink, your blue mug
still dripping in the rack:
Dad, come home. The rice is done.
I left the side gate unlatched.
Don't stop for cigarettes.
The soup has filmed over twice.

Rain needled the zinc roof. Your slippers
waited by the mat, toes aligned,
as if obedience could summon feet.
My thumb hovered; the screen went dark.

Then Auntie called from the hospital road,
not crying, which was worse.
She said your name once, and the road home
forgot how to bring you.

Now the cooker clicks to warm,
and warm, and warm, all evening—
keeping dinner ready for a man
who will never be late again.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
