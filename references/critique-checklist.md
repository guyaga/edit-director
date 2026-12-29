# Critique checklist: grade every cut, then every scene

Use in `critique` mode. Work from the cut list (`bin/cut_rhythm.py` gives the cut times), the frame
sheet you read yourself, and the `ai-video-analyzer` timestamps. The output is still a **numbered fix
list in priority order**. The scores below are a diagnostic that tells you which cuts to fix first and
why, never a grade for the whole piece.

## 1. Per cut: the rule-of-six rubric (Murch)

Score each criterion for the cut from shot A to shot B: **2** = serves it, **1** = neutral or weak,
**0** = breaks it. Multiply by the weight, add up. Maximum 200.

| Criterion | Weight | Ask at the cut | 0 looks like |
|---|---|---|---|
| Emotion | 51 | Does B make the viewer feel what this moment needs, right now? | the feeling stalls, drops or contradicts the beat |
| Story | 23 | Does B move forward what the piece is about? | repeats or detours; the viewer learns nothing |
| Rhythm | 10 | Is this the right moment to leave A, on the blink, the breath, the beat? | too early (thought unfinished) or too late (dead frames) |
| Eye-trace | 7 | Is B's point of interest where the eye was at the end of A? | the eye has to hunt across the frame |
| 2D plane | 5 | Screen direction and the 180° line kept, or broken on purpose? | subject flips sides, eyelines don't meet |
| 3D space | 4 | Is the physical layout believable across the cut? | objects or people jump position |

Reading the score:
- **150-200** a good cut. **100-149** works, look for an easy gain. **Below 100** fix it.
- **Any 0 on emotion or story is a fix, whatever the total.** A higher criterion can carry a fault
  below it (a strong emotional cut survives a small jump in space), never the reverse: a perfect match
  on action does not rescue a cut that kills the feeling.
- Don't score every cut in a 40-cut reel. Score the cuts at beat changes, every cut the analyzer or your
  eye flags, and any cut where you feel a bump.

## 2. Per cut: five fast checks (Dmytryk, Mascelli)

- [ ] **Positive reason.** Can you name why this cut is here? "Variety" and "it had been a while" are not reasons.
- [ ] **In motion.** Does the cut land inside a movement (an action, a camera move, a turn of the head)?
      Static-to-static cuts are visible; make sure they are meant.
- [ ] **Fresh, not stale.** Does B bring a new angle, size or fact? Two similar sizes of the same subject
      in a row read as a jump cut.
- [ ] **Long when unsure.** If the cut point is doubtful, err a few frames long and test again.
- [ ] **Matched where it should be.** Cut-ins match action and eyeline; cutaways need not.

## 3. Per scene / beat: does it turn? (McKee, Lumet, Mamet)

| Ask | Fail looks like | Fix |
|---|---|---|
| What value is at stake, and is its charge different at the end? (+ → −, − → +) | same charge in and out: a non-event | cut it, merge it, or find its turn |
| Where exactly is the turning point, and does the cut emphasise it? | the turn happens in a wide or mid-shot that buries it | hold, push closer, or cut to the reaction |
| Does it serve the one-line theme in the doctrine? | a nice shot about something else | cut it, however good |
| Is tension rising compared with the scene before? | two beats at the same intensity | reorder, compress, or raise the stakes |
| Juxtaposition: put the two shots side by side with no sound. Does the pair say something neither says alone? (Kuleshov/Mamet) | the second shot only repeats the first | change B so the pair makes the meaning |

## 4. Whole piece: intensity against the plan (Block)

1. Draw the story intensity per beat from the doctrine (0-10).
2. Rate the visual contrast per beat from the frame sheet: how different is it from what came before
   in space, line, shape, tone, colour, movement and rhythm (0-10).
3. They should rise and fall together, with the most contrast at the climax. Flag the beats where visual
   contrast is high but story is low (noise) or story is high but the picture is flat (wasted climax).

## 5. Then the existing checks

- Hold lengths against the doctrine's pacing table (`pacing.md`).
- Rhythm checks: `rhythm-checks.md` and `bin/cut_rhythm.py`.
- Audio: `audio.md`, then `bin/gate_audio.py`.
- Restraints broken (match cuts, ramps, transitions), and how many times.

## Output format

```
CUT REPORT, <file>, graded against EDIT-DOCTRINE.md

Scored cuts
| # | at | A -> B | Emo | Sto | Rhy | Eye | 2D | 3D | total | note |

Scenes
| beat | value in -> out | turns? | intensity plan / actual |

Fix list (priority order)
1. [00:07.4] <what is wrong> -> <the exact change> (why: rule-of-six emotion 0 / Dmytryk "positive reason")
2. ...
```
Name the principle behind each fix in a few words so the user learns the why, not just the what.
