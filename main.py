#!/usr/bin/env python3
"""Entry for ol-32-a-poem-for-the-last-message-you-never-sent.

Writes one original poem about the last message never sent
to /output/entry.txt. Stdlib only, no network, no extra files.
"""

import os

POEM = """I typed it at 2 a.m., the screen
a small cold moon against my face,
each word a match I struck, then blew out.

"I miss you" — three words, too small
to carry the weight of all the rooms
I've walked through since, still listening for your step.

I wrote I'm sorry in a hundred ways,
each one thinner than the last,
then watched the cursor blink and blink,
a lighthouse calling to no shore.

So I deleted it, letter by letter,
as if un-saying could un-want,
as if the dark would keep the secret
better than my own two hands.

It lives there still, in drafts, unsent —
not gone, just folded into the quiet,
the last true thing I almost told you,
waiting on a courage I never learned to hold."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = POEM.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")

if __name__ == "__main__":
    main()
