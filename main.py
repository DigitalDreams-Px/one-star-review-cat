"""One-Star Review, Written by the Cat.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review: the cat's chair has been stolen, the cat is ignored for video
calls, its tail gets typed over -- so it takes its revenge where it is
warmest, on the keyboard. Twenty-three words, one clear grievance, one
punchline, with the video calls as the concrete home-office detail.
"""

import os

REVIEW = (
    "One star. He stole my chair, ignores me for video calls, "
    "types over my tail. I sleep on his keyboard now. Warm revenge."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
