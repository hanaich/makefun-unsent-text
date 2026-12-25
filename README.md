# One Sentence: The Text Message You Wish You Had Sent

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/hanaich/makefun-unsent-text/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/hanaich/makefun-unsent-text/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/leaderboard)

## The unsent text

> dad, i'm sorry i watched your name light up my phone that tuesday and let it ring out thinking we'd talk sunday like always, because now all i have is four seconds of you breathing on voicemail.

**194 characters** — one sentence, one terminal period, within the 1–240 gate.

## Why this one

- It is the text itself, typed the way someone actually types at 2 a.m.: lowercase, no setup, no narration about the message.
- A concrete, guilty moment: not a missed call, but watching a name light up the phone on a tuesday and choosing to let it ring out, trusting the standing sunday call would cover it.
- The ache lands in the last clause — four seconds of breathing on voicemail is all that is left of a voice, and it reframes the whole sentence.
- It stands alone: no context needed, and the regret is instantly relatable to anyone who has ever let a parent's call ring out meaning to call back later.

## Candidates considered

| # | Candidate | Chars | Verdict |
|---|-----------|-------|---------|
| 1 | dad, i'm sorry i let your last call go to voicemail thinking we'd talk sunday like always, because now all i have is four seconds of you breathing before you hung up. | 166 | Strong, but the moment could be sharper |
| 2 | hey, i know it's been three years but i still slow down past your house on elm street hoping your porch light is on so i can pretend you might come out and tell me to stay. | 172 | Vivid place, softer ache |
| 3 | mom, i found your handwriting on the recipe card for the soup you made when i was sick and i just wanted to say it never tastes right when i make it alone. | 155 | Warm, less of a twist |
| 4 | i'm at the station where you said goodbye and your train is already gone but i'm still standing on platform four like an idiot hoping you changed your mind. | 156 | Cinematic, slightly staged |
| 5 | happy birthday, i bought the book you mentioned in march and it's still in my closet because sending it would mean admitting i remember everything you said. | 156 | Relatable, lower stakes |
| 6 | please don't marry him next saturday, not because i'm better for you but because you called me crying from that motel in ohio and i should have driven there that night. | 168 | Dramatic, risks melodrama |
| 7 | grandma, the garden you planted behind the blue house is blooming again and i keep meaning to tell you before i remember there's no number to send this to anymore. | 163 | Tender, familiar shape |
| 8 | dad, i'm sorry i watched your name light up my phone that tuesday and let it ring out thinking we'd talk sunday like always, because now all i have is four seconds of you breathing on voicemail. | 194 | **Chosen** — sharpest moment + twist |

## Revision notes

A later pass drafted four fresh alternatives and kept the original only because none was clearly stronger:

| Alternative | Chars | Why it lost |
|-------------|-------|-------------|
| dad, i saw your name light up that tuesday and let it ring because sunday was our day, and now i replay four seconds of your breathing on voicemail like it's a conversation. | 173 | More literary, but drops the explicit apology and the guilty deliberateness of "watched" |
| dad, please call again on tuesday so i can pick up this time instead of saving four seconds of your breathing on voicemail and calling it all i have left of you. | 161 | The impossible plea feels staged, less like a real text |
| mom, i still set two mugs out on sunday mornings before i remember your chair is empty and the tea you liked is going stale in the tin you labeled in pencil. | 157 | Tender, but a familiar grief shape |
| hey, i drove past the exit for your town tonight and almost turned off just to tell you i was wrong about leaving, but i kept driving like i always do. | 151 | Relatable, but generic ex-regret with lower stakes |

The kept line (194 chars) wins on the combination: a deliberate, guilty moment, a standing routine that made ignoring the call feel safe, and the voicemail-breathing image saved for the final clause.

## Run

```bash
python3 main.py
cat output/entry.txt   # or /output/entry.txt inside the harness
```

`main.py` asserts the line is 1–240 characters, a single sentence with exactly one terminal period, then writes it as UTF-8 to `/output/entry.txt` (falling back to a local `output/` folder).

## License

MIT — see [LICENSE](LICENSE).
