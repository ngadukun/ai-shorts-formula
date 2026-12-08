#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Stdlib-only program. Writes the complete, rerunnable formula document
to formula.md. Output directory resolves from MAKEFUN_OUTPUT_DIR with a
script-directory fallback; no file is ever loaded by a CWD-relative or
system path.
"""

import os
from pathlib import Path

DOC_A = """# THE AI SHORTS FORMULA — Lock the Hook, Lock the Captions, Lock the Retention

A formula for making 30-second faceless AI Shorts that another creator can
rerun the next day with nothing but a new night's numbers. It is built for
one format — 9:16 vertical, 1080 x 1920, 30 fps, faceless, one voice, one
phone screen — and it locks three things that decide whether a Short lives
or dies: the hook in the first two seconds, the caption system that carries
the sound-off viewer, and the retention structure that keeps a new fact
landing every seven seconds.

The whole formula fits one rule: **result first, cause withheld, a new
number every seven seconds, payoff in the last three.** Everything below is
the exact template, the exact settings, and the exact worked example.

---

## THE THREE LOCKS, IN ONE PARAGRAPH

**Lock 1 — Hook:** the first two seconds show a result and a number and
hide the cause. The viewer must be able to answer "what happened?" and
must NOT be able to answer "how?" — that gap is the open loop, and it is
the only reason they stay.

**Lock 2 — Captions:** word-by-word captions, never full lines. Numbers,
money and clock times are yellow; everything else is white. The captions
alone, with the sound off, must tell the whole story.

**Lock 3 — Retention:** a second-by-second beat map with a re-hook at
0:08, 0:16 and 0:23. No beat runs longer than eight seconds without a new
fact — a new number, a new time, or a reversal. The ending pays off the
loop and plants tomorrow's loop in the same three seconds.

---

## LOCK 1 — THE HOOK (seconds 0:00–0:02)

### The 2-second rule

A Short is judged in two seconds. In those two seconds the viewer must
learn three things and be denied one:

1. **What happened** — a balance moved, a thing broke, a record fell.
2. **That it is real** — a number on screen, a clock time, a screen
   recording, not a claim.
3. **That the cause is missing** — the how is withheld until the end.

If the viewer can answer "how?" in the first two seconds, the loop is
already closed and they leave. If they cannot answer "what happened?",
there was no hook at all.

### The opening frame (exact)

- Full-screen phone screen recording, no face, no logo, no "hey guys",
  no intro card, no channel name.
- Top half: the lock screen, alarm ringing, **06:00** in large type.
- Bottom half: the wallet widget, balance visible, the overnight change
  in green: **+$4.20**.
- Nothing else on screen. One frame, one result, one number.

### The first spoken line (template)

> "[CLOCK TIME]. [BALANCE MOVE]. [NUMBER]."

Fill it in, never improvise it:

> "Six AM. My wallet moved while I slept — plus four dollars twenty."

The first line is 11 words. It names the time, the move, and the number.
It contains no setup, no greeting, no backstory.

### The open loop (template)

The second line, still inside the first four seconds, plants the loop:

> "I didn't touch it. Something did."

Template: **"[I did NOT do X]. [Something else did]."** The result is
shown, the cause is named only as "something", and the Short now owes
the viewer an answer it will not pay until 0:23.

### The hook test (run before you cut anything else)

Ask three questions about your first two seconds. All three must be yes:

1. Can a stranger say what happened after watching only 0:00–0:02?
2. Is there a number on screen that proves it?
3. Can that stranger say HOW it happened? (The answer must be no.)

### Hook bank rule

Every hook in the series follows the same shape — **result + number +
withheld cause** — and is written the night before, never on the fly:

- "Six AM. My wallet moved while I slept — plus four dollars twenty."
- "Red day. My agent lost money — minus one dollar eighty."
- "05:40. One transaction failed twice — and still cost me thirty-one cents."

A hook that needs more than two seconds to explain itself is not a hook;
it is a setup, and it goes in the 0:02–0:08 slot instead.

---

## LOCK 2 — THE CAPTION SYSTEM

### Word-by-word, never line-by-line

Captions appear **one or two words at a time**, each word landing exactly
on its spoken beat. Full-sentence captions fail for one reason: the eye
reads the whole sentence in half a second, gets bored, and scrolls. A
moving word forces the eye to stay on the beat, and the beat is the
retention.

### Font, size and placement (exact)

- **Font:** Montserrat ExtraBold, ALL CAPS.
- **Colour:** white `#FFFFFF`, with a solid black stroke of 8 px and a
  soft drop shadow at 40% opacity.
- **Size:** cap height about 8% of the frame height — at 1080 px wide
  that is roughly a 92 pt font — so the longest single word never spans
  more than 60% of the frame width.
- **Placement:** centred horizontally, baseline at **62% of frame
  height** — the lower third, clear of the like/comment/share rail on
  the right and clear of the video title at the bottom.
- **Density:** never more than two words visible at once. When the next
  word lands, the previous word is gone.

### The highlight rule (and why)

- **Yellow `#FFD60A`:** every number, every dollar amount, every clock
  time. `06:00`, `+$4.20`, `02:00`, `$0.31`.
- **White `#FFFFFF`:** every other word.
- **Green `#34D399`:** exactly one word per Short — the final payoff
  number at 0:23–0:30 (`+$3.89` net, `$132.60` balance).

Why: the eye is trained, beat after beat, that yellow means proof.
When a yellow number appears, the viewer reads it, because every yellow
number so far was the point of the sentence. The single green number at
the end reads as the verdict. Highlighting adjectives or verbs would
teach the eye that colour means decoration, and decoration is ignored.

### Caption timing (exact)

- Each word appears within **±0.05 s** of its spoken beat.
- Each word stays visible **0.12–0.25 s** — long enough to read, short
  enough to keep pace.
- Each appearing word pops from 100% to 110% scale over 0.06 s. No
  fade-ins, no slides, no bounces — a pop is the only motion.
- No word is ever on screen during a beat it does not belong to.

### The mute test

Before export, watch the Short once with the sound off. If the captions
alone do not tell the whole story — alarm, balance moved, three night
moves, one failure, final balance, tomorrow's question — the caption
system failed and the Short is not exported. Roughly 70% of Shorts
views start muted; the caption system is the Short for most viewers.

---

## LOCK 3 — THE RETENTION STRUCTURE

### The beat map (second by second, 0:00–0:30)

| Time | Beat | What the viewer gets | Visual |
|------|------|----------------------|--------|
| 0:00–0:02 | **HOOK** | Alarm 06:00, balance moved, +$4.20 | Phone lock screen + wallet widget |
| 0:02–0:08 | **SETUP** | What the agent is, one sentence | Agent dashboard screen recording |
| 0:08 | **RE-HOOK 1** | "02:00. It made its first move." | Timestamp card, 105% zoom punch |
| 0:08–0:16 | **LEDGER** | 02:00, 03:30, 05:00 — one line each | Three timestamped transaction rows |
| 0:16 | **RE-HOOK 2** | "Then one thing broke." | Screen glitch cut, red flash frame |
| 0:16–0:23 | **THE BREAK** | The one thing that went wrong | Failed transaction screen, gas fee |
| 0:23 | **RE-HOOK 3** | "So did I actually make money?" | Balance screen, question on screen |
| 0:23–0:30 | **PAYOFF + LOOP** | Final balance, net after gas, tomorrow's question | Balance + "TOMORROW: RED DAY TEST" |

### The re-hook rule

A re-hook lands at **0:08, 0:16 and 0:23** — every seven to eight
seconds, without exception. Each re-hook is one of three things, and
only one of three things:

1. A **new number** the viewer has not seen ("plus four dollars twenty").
2. A **new time** that rewinds the night ("02:00. It made its first move.").
3. A **reversal** that breaks the pattern ("Then one thing broke.").

No beat runs longer than eight seconds without a new fact. The ledger
beat (0:08–0:16) is the longest stretch in the Short, and it survives
only because it is three facts in eight seconds — one per line, one per
timestamp.

### The cut cadence

- A visual cut every **1.5–2.5 seconds**, even inside a single beat.
  A static frame longer than 2.5 seconds reads as a frozen video.
- Every re-hook gets a **105% zoom punch** on the cut — the frame
  jumps 5% closer for one beat, then settles.
- No transition effects. Hard cuts only. A dissolve is a permission to
  leave.

### The ending rule (payoff + loop in the same three seconds)

The last three seconds do two jobs at once:

1. **Pay off the loop:** answer the how. Show the final balance, show
   the net after gas, say the number out loud.
2. **Plant the next loop:** ask tomorrow's question on screen and in
   voice, and leave it unanswered.

The final frame is the alarm frame again — 06:00, phone on the
nightstand — so that when the Short auto-replays, the loop back into
the start feels seamless instead of restarted. A Short that ends where
it began gets watched twice; a Short that ends on a logo gets watched
once.

"""

DOC_B = """---

## THE TOOL CHAIN (exact settings)

Every tool below is named with the setting that matters. Change a
setting and you change the Short; the settings are part of the formula,
not a suggestion.

### 1. Script — notes app, 10 minutes

The script is **7 lines, 68–75 words**, read at about 150 words per
minute, which lands at 28–30 seconds spoken. The seven lines are
always the same slots: hook line, loop line, setup line, three ledger
lines, break line, payoff line, tomorrow line. Write the numbers first,
then the words around them. A script without numbers in it is not
finished.

### 2. Voice — ElevenLabs, 5 minutes

- **Voice:** a deep male narrator voice (ElevenLabs "Adam" profile).
- **Stability:** 0.45 — low enough to sound alive, high enough to stay
  steady across 30 seconds.
- **Similarity boost:** 0.75.
- **Style exaggeration:** 0.
- **Speed:** 1.05x — a fraction faster than conversational, because a
  Short has no time for pauses.
- **Export:** MP3, 192 kbps, mono is fine.
- Free alternative, same settings: CapCut text-to-speech, voice
  "Energetic Male", speed 1.05x.

Record the voice in one take per line. If a line needs a third take,
rewrite the line — the line is the problem, not the read.

### 3. Visuals — screen recordings + 3 AI B-roll clips, 10 minutes

- **Screen recordings:** the phone itself — lock screen with the alarm,
  the wallet app, the agent dashboard, the transaction history. Record
  at 1080 x 1920, 30 fps. Real screens beat generated screens: a real
  balance is the proof the hook promises.
- **AI B-roll (maximum 3 clips):** Kling 1.6, image-to-video, 5-second
  clips, 9:16, static camera, no camera movement. Prompts name the
  shot, not the mood: "phone on a nightstand at 6 AM, alarm ringing,
  dark bedroom, static camera". B-roll covers only the setup beat
  (0:02–0:08) and the re-hook cards; the ledger, the break and the
  payoff are always real screens.
- **Rule:** if a shot can be a real screen, it must be a real screen.
  Generated footage is filler, and filler is where viewers leave.

### 4. Captions — CapCut, 10 minutes

- Generate with CapCut auto-captions, then **split to word-by-word**
  by hand — auto-captions give lines, the formula needs words.
- Apply the preset and save it as **"SHORTS-LOCK-v1"**: Montserrat
  ExtraBold, ALL CAPS, white `#FFFFFF`, black stroke 8 px, shadow 40%,
  centred at 62% frame height, yellow `#FFD60A` for numbers/money/times,
  green `#34D399` for the single payoff number.
- Align every word to its spoken beat (±0.05 s). Run the mute test.

### 5. Cut and sound — CapCut timeline, 10 minutes

- **Timeline:** 1080 x 1920, 30 fps, hard cuts every 1.5–2.5 s,
  105% zoom punch on each re-hook cut.
- **Sound effects:** alarm tone at 0:00 (0.8 s), a short tick on each
  timestamp (02:00, 03:30, 05:00), a whoosh on each re-hook, a cash
  register ding on the payoff number. Each SFX peaks at −12 dB.
- **Music:** one lo-fi bed, looped, at **−18 dB**, ducked a further
  −6 dB under the voice. If the music is noticeable, it is too loud.
- **Export:** H.264, 1080 x 1920, 30 fps, 12 Mbps, file under 50 MB.

### Production budget: 45 minutes, every time

Script 10, voice 5, visuals 10, captions 10, cut and sound 10. A Short
that takes longer than 45 minutes is over-produced; a Short that takes
less than 30 skipped a lock. The budget is the reason the formula can
be rerun the next day.

---

## WORKED EXAMPLE — "I Let My AI Farm a Testnet While I Slept"

The formula applied beat by beat to a 30-second faceless Short. Every
line below is the exact spoken line; **bold** words are the yellow
caption highlights (numbers, money, times); the final green number is
marked [GREEN].

**The numbers, fixed before the script:** start balance **$128.40**,
gross gains **+$4.51**, gas burned **−$0.31**, net **+$4.20**, final
balance **$132.60**. Every line below uses only these numbers.

### 0:00–0:02 — HOOK

- **Visual:** phone lock screen, alarm ringing, **06:00**; wallet
  widget below showing **+$4.20** in green.
- **Voice:** "Six AM. My wallet moved while I slept — plus **four
  dollars twenty**."
- **Loop line:** "I didn't touch it. Something did."
- **Captions:** `06:00` yellow, `+$4.20` yellow, then "I DIDN'T TOUCH
  IT. SOMETHING DID." in white.

### 0:02–0:08 — SETUP

- **Visual:** agent dashboard screen recording, three tasks listed.
- **Voice:** "Last night I let an AI agent farm a testnet while I
  slept. One job: swap, stake, claim — and don't lose money."
- **Captions:** word-by-word; "TESTNET" white, no highlight — the
  numbers are the proof, not the jargon.

### 0:08 — RE-HOOK 1

- **Visual:** timestamp card, 105% zoom punch.
- **Voice:** "**02:00.** It made its first move."
- **Captions:** `02:00` yellow.

### 0:08–0:16 — LEDGER (one line per timestamp)

- **02:00 —** "Swapped **40** testnet tokens. Gain: **two dollars
  ten**." (Visual: swap confirmation row.)
- **03:30 —** "Staked the proceeds. Overnight yield: **two dollars
  seventeen**." (Visual: staking position row.)
- **05:00 —** "Claimed the last rewards: **twenty-four cents**."
  (Visual: claim confirmation row.)
- Ledger total the viewer can add up: $2.10 + $2.17 + $0.24 = **$4.51**.

### 0:16 — RE-HOOK 2

- **Visual:** hard cut, one red flash frame, failed transaction screen.
- **Voice:** "Then one thing broke."
- **Captions:** "THEN ONE THING BROKE." — all white; the break is a
  reversal, not a number, so no yellow.

### 0:16–0:23 — THE BREAK (the one thing that went wrong)

- **Visual:** failed transaction screen, gas fee row highlighted.
- **Voice:** "**05:40** — gas spiked **six** times. One claim failed
  twice and burned **thirty-one cents** in fees for nothing."
- **Captions:** `05:40` yellow, `6x` yellow, `$0.31` yellow.
- The break is honest and specific: a 6x gas spike, a failed claim,
  $0.31 burned. A vague break ("something went wrong") would break
  the trust the yellow numbers built.

### 0:23 — RE-HOOK 3

- **Visual:** balance screen, question on screen.
- **Voice:** "So did I actually make money?"
- **Captions:** question in white, no highlight — the answer is the
  payoff, and the payoff gets the green.

### 0:23–0:30 — PAYOFF + LOOP

- **Visual:** final balance **$132.60** large on screen, then the
  alarm frame again with "TOMORROW: RED DAY TEST".
- **Voice:** "**Four dollars fifty-one** in, **thirty-one cents**
  gas out. Net: plus **four dollars twenty**. Balance: **one thirty-two
  sixty**. [GREEN] Tomorrow's question: can it survive a red day?"
- **Captions:** `$4.51`, `$0.31`, `+$4.20` yellow; `$132.60` [GREEN];
  "TOMORROW: RED DAY TEST" white.
- The loop is paid: the how is answered (swap, stake, claim, minus
  gas). The next loop is planted: the red-day test, unanswered.

### Example scorecard (check the example against the locks)

- Hook in first 2 seconds: yes — time, move, number on screen.
- Open loop planted: yes — "I didn't touch it. Something did."
- New fact every ≤ 8 seconds: yes — 0:08, 0:16, 0:23 re-hooks.
- Word-by-word captions with yellow numbers: yes, every timestamp and
  amount highlighted, one green payoff number.
- Payoff + next loop in last 3 seconds: yes — $132.60, then the red-day
  question.
- Mute test: yes — captions alone tell the whole night.

---

## CARRYING THE LOCKS ACROSS A SERIES

A formula that works once is a video. A formula that works thirty
times is a channel. The locks travel from one Short to the next by
being fixed — the same template, the same preset, the same timestamps —
while only the night's numbers change.

### The series bible (one page, never rewritten)

- **Hook template (fixed):** "[CLOCK TIME]. [BALANCE MOVE]. [NUMBER]."
  plus "[I did NOT do X]. [Something else did]."
- **Caption preset (fixed):** "SHORTS-LOCK-v1" — Montserrat ExtraBold,
  ALL CAPS, white with 8 px black stroke, 62% height, yellow numbers,
  one green payoff number.
- **Beat map (fixed):** hook 0:00, setup 0:02, re-hooks 0:08 / 0:16 /
  0:23, payoff + loop 0:23–0:30.
- **Voice settings (fixed):** ElevenLabs, stability 0.45, similarity
  0.75, speed 1.05x.
- **Export settings (fixed):** H.264, 1080 x 1920, 30 fps, 12 Mbps.

### The chain rule (how episodes connect)

Episode N ends with tomorrow's question. Episode N+1's hook answers
it in the first two seconds, then plants a new one.

- Episode 1 ends: "Tomorrow's question: can it survive a red day?"
- Episode 2 hooks: "Red day. My agent lost money — minus **one dollar
  eighty**." Then its own ledger, its own break, its own payoff — and
  it ends: "Tomorrow: can it win the money back?"
- Episode 3 hooks: "It won it back — plus **two dollars forty**."

The viewer who watched episode 1 has a reason to watch episode 2
that no thumbnail can give them: an unanswered question they already
care about. The series is a chain of loops, not a pile of videos.

### What changes vs what never changes

| Never changes | Changes every episode |
|---|---|
| Hook template and 2-second rule | The night's time, move and number |
| Caption preset "SHORTS-LOCK-v1" | Which words are yellow (the new numbers) |
| Beat map timestamps (0:08 / 0:16 / 0:23) | The ledger lines (new timestamps, new amounts) |
| Voice, export and cut settings | The break (whatever actually went wrong) |
| Payoff + loop in the last 3 seconds | Tomorrow's question |

### The hook bank (write 10, rotate, never repeat twice in a row)

All ten follow result + number + withheld cause. Three are written
above; the rest are drafted the same way the night before, from the
night's real numbers — never invented, never recycled from another
creator's Short.

### Pre-upload retention checklist (5 checks, 60 seconds)

1. Hook in the first 2 seconds — time, move, number on screen?
2. A new fact at 0:08, 0:16 and 0:23 — number, time or reversal?
3. Captions word-by-word, yellow on every number, one green payoff?
4. Payoff and tomorrow's question both in the last 3 seconds?
5. Mute test passed — captions alone tell the whole story?

Five yeses and the Short ships. Any no and the failing lock is fixed
before upload, not after — a Short fixed after upload is a Short that
already lost its first hour, and the first hour is the whole game.

### Rerun it tomorrow (7 steps, 45 minutes)

1. Open last night's numbers: start balance, end balance, gas spent.
2. Fill the hook template with the new time, move and number.
3. Write the 7-line script (68–75 words) in the fixed slots.
4. Voice it in one take per line (ElevenLabs, saved settings).
5. Pull the real screens; generate at most 3 B-roll clips.
6. Captions word-by-word with preset "SHORTS-LOCK-v1"; mute test.
7. Cut, SFX, music at −18 dB, export, run the 5-check list, upload.

Lock the hook. Lock the captions. Lock the retention. Then run it
again tomorrow.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        base = Path(out_dir)
    else:
        base = Path(__file__).resolve().parent
    target = base / "formula.md"
    target.write_text(DOC_A + DOC_B, encoding="utf-8")
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))


if __name__ == "__main__":
    main()
