"""One Sentence: The Text Message You Wish You Had Sent.

The entry is the unsent text itself: one lowercase sentence, typed
the way it would have been typed, with a concrete moment (a name
lighting up a phone on a tuesday, a standing sunday call) and the
ache saved for the last clause (four seconds of breathing left on
voicemail). Writes it to /output/entry.txt, with a local output/
fallback for testing outside the harness.

Revision pass: four fresh alternatives were drafted and compared
(a tighter "replay it like a conversation" cut, an impossible
"please call again" plea, a two-mugs grief image, and a highway-exit
almost-turn). None beat the original: "watched" carries the guilt
of a deliberate choice, the apology is explicit, and the voicemail
breathing still lands hardest as the final image, so the line is
kept verbatim at 194 characters.
"""

import os

# The unsent text itself: exactly one sentence, 194 of 240 chars.
# "watched ... let it ring out" = the guilty choice; "sunday like
# always" = the routine that made it feel safe; the voicemail
# breathing is saved for last so the sentence ends on the loss.
LINE = (
    "dad, i'm sorry i watched your name light up my phone that "
    "tuesday and let it ring out thinking we'd talk sunday like "
    "always, because now all i have is four seconds of you "
    "breathing on voicemail."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"length {len(LINE)} outside 1..240"
    assert LINE.endswith("."), "must end with a terminal period"
    assert LINE.count(".") == 1, "exactly one sentence: one period only"
    assert "!" not in LINE and "?" not in LINE, "no extra sentence ends"
    assert "\n" not in LINE, "single line only"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
