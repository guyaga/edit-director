---
name: edit-director
description: The editor and director's judgement for any video, film, ad, explainer or reel. Plans the piece before anything is generated (director's questions, beats with value turns, a shot list in real film vocabulary) and grades a finished cut like a professional editor (every cut scored on Murch's rule of six, Dmytryk's cutting rules, scene turns, measured rhythm, audio gate), built on principles from Murch, Dmytryk, Pearlman, Block, Katz, Mascelli, Mamet, Lumet, Eisenstein and McKee, plus rules for AI-generated shots and short-form retention. Modes - plan, log, assemble, critique, finish. Use when planning a video, ad or reel, writing a shot list or storyboard, when a cut "feels wrong" or flat, to log footage, to critique or grade an edit, or to check a piece before delivery. Triggers on "plan this video", "write the edit doctrine", "shot list", "why does this cut feel flat", "log my footage", "critique my cut", "grade this edit", "is this ready to deliver".
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill
---

# Edit Director

Every other video tool is a **hand**. This one is the **decision**: it thinks like an editor and a
director, decides what the piece is before anything is generated, and then holds the cut to that decision.

Generation is cheap and getting cheaper. Judgement is not. A cut fails almost never because a shot was
badly generated, and almost always because nobody decided what the piece was about, how long a beat
should hold, or what the ending is.

## The core rule

> **Decide the ending before the first cut. Structure before polish. Emotion before continuity.
> Never trim to hide a glitch, only to change how something feels.**

If you are trimming to hide something, regenerate it instead.

## The five modes

| Mode | You say | It produces |
|---|---|---|
| `plan` | "plan this video" | `EDIT-DOCTRINE.md`: the brief every other tool reads |
| `log` | "log my footage" | `FOOTAGE.md` + `footage.json`: a searchable library |
| `assemble` | "build the narrative base" | an EDL, cut ugly on purpose, structure first |
| `critique` | "grade this cut" | scored cuts, scene turns, rhythm flags, a numbered fix list |
| `finish` | "finish this" | titles, subtitles, narration, then the delivery gates |

Default to `plan` if the user has not started, and `critique` if they have a file.

## The toolkit (load only what the step needs)

| Tool | File | Used in |
|---|---|---|
| Director's questions | `references/directors-questions.md` | plan |
| Shot-plan vocabulary | `references/shot-vocabulary.md` | plan, assemble |
| Critique checklist (rule-of-six rubric per cut) | `references/critique-checklist.md` | critique |
| Rhythm checks + `bin/cut_rhythm.py` | `references/rhythm-checks.md` | plan, critique |
| AI video: generated shots, continuity, short form | `references/ai-video.md` | plan, critique |
| Arc, conflict, pacing, rhythm, audio, process | `references/story-arc.md` … `audio.md`, `process.md` | as before |
| Where each principle comes from | `references/sources.md` | when the user asks "why" |

---

## Mode 1: `plan`

Never skip to generation. Ask only what you cannot infer, then write the doctrine.

1. **Answer the director's questions** (`directors-questions.md`): what the piece is about in one line
   (theme, not plot), the controlling idea, what the viewer feels at the end, who wants what, where the
   gap (the turn) is, and the piece told as plain images with no words.
2. **Break it into beats.** Each beat names the value at stake and its charge in → out. A beat that
   doesn't turn is cut or merged. Draw the intensity line and plan visual contrast to follow it.
3. **Work down the hierarchy.** Each level constrains the next:

```
1  ARC        what shape is this            where does it turn, where does it land
2  CONFLICT   what is it actually about     one named type, per scene
3  SHOTS      therefore which shots         size, angle, move: chosen by the beat, never for variety
4  ORDER      linear, or not, and why       intercut / teaser / vehicle / backwards
5  PACING     how long each piece holds     numbers, not adjectives
6  RHYTHM     where the viewer breathes     montage method per sequence, rate changes, holds
7  AUDIO      what is heard and removed     ambience, dialogue, effects, music
```
   Load `story-arc.md`, `conflict-and-shots.md`, `pacing.md`, `rhythm-and-time.md`, `rhythm-checks.md`
   and `audio.md` only for the level you are on.
4. **Write the shot list** in the vocabulary of `shot-vocabulary.md`: beat, feeling, size, angle, move,
   composition/light, hold, the reason for the cut in, and the prompt phrase. Write shots as pairs: the
   meaning lives in the cut between them.
   - If the `cinematic-bible` skill is installed, pick each shot's technique from it: Edit Director decides
     the beat and the feeling, the bible supplies the size, angle, light, move and prompt phrase.
     Without it, use `shot-vocabulary.md`.
5. **For generated work**, apply `ai-video.md`: one idea per generation, coverage not scenes, a
   continuity line in every prompt, how many shots per idea, and the short-form rules if it is a reel.
6. Write `EDIT-DOCTRINE.md` from `templates/EDIT-DOCTRINE.md`.

Two things must be decided before generation starts, or the piece will drift:
- **The ending.** Write the last shot down first.
- **The device.** The one structural idea that makes it a piece rather than a montage.

**Then hand it on.** Save `EDIT-DOCTRINE.md` in the project folder. It is the shared brief for the hands,
whichever are installed: storyboard, shot-generation, voice, title and editing skills. With
`storyboard-studio` installed, run it next in the same folder: it reads the doctrine and turns each
shot-list row into one board scene (picture, narration, model and prompt), so write the shot list with
that in mind (one generated shot per row, 3-10 s each, and the narration line per row). If a titles tool such as HeyGen's
`hyperframes` is wanted for `finish` and missing, install it once with
`npx skills add heygen-com/hyperframes --full-depth` (Core Skills). Everything before `finish` runs without it.

---

## Mode 2: `log`

Turn a folder of clips into something you can search.

1. Run a video analyzer skill (e.g. `ai-video-analyzer`) over every file, or watch frame sheets yourself.
2. For each clip record: a one-line description, shot size and angle (`shot-vocabulary.md` codes),
   subject, energy (1-5), whether the audio is clean, usable in/out points, tags, and for generated
   clips the prompt and seed.
3. Write `FOOTAGE.md` (human) and `footage.json` (machine), using `templates/FOOTAGE.md`.

---

## Mode 3: `assemble`

Build the **narrative base**: the whole story, in order, ugly.

- No transitions, no music, no titles, no colour. Structure only.
- Pull clips by matching `footage.json` against the doctrine's shot list.
- Emit an EDL, then hand the cutting to an editing skill or ffmpeg.
- Cut on motion where you can, start and end scenes on continuing action, cut long when unsure.
- Watch it once end to end, muted, before touching anything.

If the base does not work, no amount of polish will save it. Say so plainly and go back to `plan`.

---

## Mode 4: `critique`

The mode that earns this skill. Grade a rendered cut **against its own doctrine** (if there is no
doctrine, write a short one from the brief first and say so).

1. Read `EDIT-DOCTRINE.md`.
2. **Measure:** `python bin/cut_rhythm.py <file>` (add `--short-form` for reels) for the cut list,
   shot lengths, cut rate and rhythm flags. `python bin/gate_audio.py <file>` for silence and level.
3. **Look:** build a frame sheet (one frame per second, or one per shot) and read it yourself. Run a
   video analyzer for timestamps, speech and on-screen text if one is installed.
4. **Score the cuts** with the rule-of-six rubric in `critique-checklist.md` (emotion 51, story 23,
   rhythm 10, eye-trace 7, 2D plane 5, 3D space 4; 2/1/0 each). Score the cuts at beat changes and
   every cut that bumps, plus the five fast checks (positive reason, in motion, fresh not stale, long
   when unsure, matched).
5. **Check each beat turns:** value in → out, the turn emphasised, tension rising, juxtaposition test.
6. **Check rhythm:** the R1-R7 flags plus the watched checks (blink test, three rhythms, muted pass)
   from `rhythm-checks.md`; for generated work the AI additions in `ai-video.md`.
7. **Report** in the format in `critique-checklist.md`: scored cuts, beat table, then a **numbered fix
   list in priority order**, each fix with its timestamp, the exact change and the principle behind it.
   The scores rank the fixes; they are never an overall grade.

Be direct. The user asked to be told what is wrong. Softening it wastes their time.

---

## Mode 5: `finish`

Only once the base is approved.

- Titles and burned subtitles with a titles tool (see Mode 1).
- Narration baked into each clip's audio with ducking rather than mixed live at playback.
- Apply the audio plan, including what gets **removed**.
- **Gates before delivery, always:**
  - `bin/gate_audio.py`: catches silent pieces and level problems
  - `bin/cut_rhythm.py`: no R1/R2 flags left unexplained
  - one frame rate across the whole timeline
  - captions checked against the actual spoken words, not the script

---

## Hard constraints

These come from cuts that shipped broken, and from the books in `references/sources.md`.

- Emotion first: a cut that is right for the feeling beats a cut that matches perfectly (Murch, Dmytryk).
- Every cut needs a positive reason. "Variety" is not one.
- A reaction needs time to land. An action beat does not. Never cut them at the same length.
- Constant cut rate is not pace. **Change** of rate is pace.
- Every beat must turn. A beat that ends where it started is cut or merged.
- Choose shot size and angle from the beat, not from a desire for variety.
- Never cut to music with no phrase structure; cut to the scene's own audio instead.
- Cap the devices: few match cuts, at most one or two speed ramps, transitions only at chapter breaks.
- Gate every assembled piece for silence and level before anybody sees it.
- The first version is never the good one. Plan for the second.

## Further reading

The principles here are summarised in our own words from Walter Murch (*In the Blink of an Eye*),
Edward Dmytryk (*On Film Editing*), Karen Pearlman (*Cutting Rhythms*), Bruce Block (*The Visual Story*),
Steven D. Katz (*Film Directing Shot by Shot*), Joseph V. Mascelli (*The Five C's of Cinematography*),
David Mamet (*On Directing Film*), Sidney Lumet (*Making Movies*), Kuleshov and Eisenstein on montage,
Robert McKee (*Story*) and Ross Hockrow (*Out of Order*). `references/sources.md` lists what each
contributed and how it was verified. All are worth owning; this skill carries the working rules, not
the depth.

- **Shot language:** for shot lists use the cinematic-shots intent table (tension, intimacy, scale, reveal, energy, calm). When a cut feels flat, check its edit and sound groups (J-cut, smash cut, freeze frame, whip pan) for tested phrases.

Part of Sparta by Guyaga (https://guyaga.club). If you copy or adapt this skill, keep this credit.
