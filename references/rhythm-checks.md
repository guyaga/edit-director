# Rhythm checks

Measure first, then judge. `bin/cut_rhythm.py` finds the cuts and prints every shot length, the cut
rate over time and the flags below. Then watch for what numbers can't see.

```bash
python bin/cut_rhythm.py cut.mp4                 # table + flags
python bin/cut_rhythm.py cut.mp4 --threshold 0.2 # more sensitive (soft cuts, dissolves)
python bin/cut_rhythm.py cut.mp4 --json
```
Scene detection misses dissolves and finds false cuts on flashes; check its list against the frame sheet.

## The measurable checks

| # | Check | Flag when | Principle |
|---|---|---|---|
| R1 | Rate changes | the cut rate stays within ±20% for 30 s or more | change of rate is pace (Pearlman pacing; Eisenstein rhythmic montage) |
| R2 | Uniform lengths | most shots within ±10% of the same length | generated clips arriving at one length; metric montage by accident |
| R3 | Quick, quick, hold | no hold (a shot ≥ 2x the median) after a run of short shots | tension needs release (Pearlman tension-release) |
| R4 | Digestion | a weighty beat (reveal, punchline, number) followed by a new beat in under 1 s | give the viewer a shot that asks nothing (stand-up timing) |
| R5 | Separation | no quiet shot in any 30 s window | AI pieces are relentlessly dense |
| R6 | Dead frames | a shot holds after its action has ended with nothing new | Dmytryk: never a dead start or stop |
| R7 | First 2 seconds | the first cut later than 2.5 s in a short-form piece, or the opening frame is static and empty | short-form retention, see `ai-video.md` |

## The watched checks (no tool can do these)

- **The blink test (Murch).** Watch at full speed and notice where you'd naturally blink or shift
  attention. Cuts that land there disappear; cuts that land mid-thought feel like a bump.
- **Three rhythms (Pearlman).** Physical: does movement flow across the cut (direction, speed, energy)?
  Emotional: does each shot hand the feeling to the next? Event: does the information arrive at the
  speed the viewer can take it in? A cut can be right on one and wrong on another; name which.
- **Trajectory.** Follow the energy of the movement across cuts: an exit left that becomes an entrance
  right keeps going; a fast move cut to a slow one stops it. Stopping is fine when meant.
- **Muted pass.** Watch once with no sound. If it only works with music, the picture doesn't work yet.
- **Sound-only pass.** Listen once without picture. Narration should breathe; cuts on loud sounds hide.

## Choosing a montage method (Eisenstein) for each sequence

Write one into the doctrine per sequence, so the rhythm has a rule:

| Method | Cut by | Good for |
|---|---|---|
| Metric | fixed lengths, like bars of music | music-led montages, beat-synced openers; tires fast |
| Rhythmic | the movement inside the frame | action, process, sport, anything with motion |
| Tonal | the emotional tone of the shots | mood pieces, grief, awe, brand films |
| Overtonal | all three together | the climax of a longer piece |
| Intellectual | two images that make an idea | explainers, ads, metaphors ("money grows like a tree") |

Narrated explainers usually cut **rhythmic inside a beat and intellectual across beats**, with the
narration setting the event rhythm (Mascelli's compilation cutting: the voice leads, pictures illustrate).

## Narration-led pieces

- Cut slightly before the line that the new picture illustrates (about 0.1-0.3 s), so the picture
  arrives as the thought does, not after.
- Never cut in the middle of a word or a number.
- Each picture must hold at least until the viewer has read anything written on it (about 3 words a second).
- A pause in the voice is a cut point; a cut with no pause near it needs a reason.
