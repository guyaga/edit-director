---
name: edit-director
description: The judgement layer for video work. Decides what the film is before anything is generated, then grades the cut against that decision. Use when planning a video, film, ad, explainer or reel; when a cut "feels wrong" but nobody can say why; when footage needs logging into a usable library; or when a finished piece needs checking before delivery. Modes - plan, log, assemble, critique, finish. Triggers on "plan this video", "write the edit doctrine", "why does this cut feel flat", "log my footage", "critique my cut", "grade this edit", "is this ready to deliver".
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Skill
---

# Edit Director

Every other video tool in this bundle is a **hand**. This one is the **decision**.

Generation is cheap and getting cheaper. Judgement is not. A cut fails almost never because
a shot was badly generated, and almost always because nobody decided what the piece was, how
long a beat should hold, or what the ending is. This skill makes those decisions explicit,
writes them into a file, and then holds the work to that file.

## The core rule

> **Decide the ending before the first cut. Structure before polish. Never trim to hide a
> glitch, only to change how something feels.**

If you are trimming to hide something, regenerate it instead.

## The five modes

| Mode | You say | It produces |
|---|---|---|
| `plan` | "plan this video" | `EDIT-DOCTRINE.md` — the brief every other tool reads |
| `log` | "log my footage" | `FOOTAGE.md` + `footage.json` — a searchable library |
| `assemble` | "build the narrative base" | an EDL, cut ugly on purpose, structure first |
| `critique` | "grade this cut" | a numbered fix list, per beat |
| `finish` | "finish this" | titles, subtitles, narration, then the delivery gates |

Default to `plan` if the user has not started, and `critique` if they have a file.

---

## Mode 1 — `plan`

Never skip to generation. Ask only what you cannot infer, then write the doctrine.

Work down this hierarchy in order. Each level constrains the next, which is the whole point:

```
1  ARC        what shape is this            where does it turn, where does it land
2  CONFLICT   what is it actually about     one named type, per scene
3  SHOTS      therefore which shot sizes    chosen by the conflict, never for variety
4  ORDER      linear, or not, and why       intercut / teaser / vehicle / backwards
5  PACING     how long each piece holds     numbers, not adjectives
6  RHYTHM     where the viewer breathes     separation, montage, compression
7  AUDIO      what is heard and removed     ambience, dialogue, effects, music
```

Load `references/story-arc.md`, `references/conflict-and-shots.md`, `references/pacing.md`,
`references/rhythm-and-time.md` and `references/audio.md` only for the level you are on.

Write the result to `EDIT-DOCTRINE.md` using `templates/EDIT-DOCTRINE.md`.

**Then hand it on.** The doctrine is the shared brief:
- `storyboard-production` for boards
- `seedance-2-prompt-engineer` / `seedance-make-video` / `kling-cli` for shots
- `hyperframes` for titles and subtitles
- `ai-voice-audio` for narration

Two things must be decided before generation starts, or the piece will drift:
- **The ending.** Write the last shot down first.
- **The device.** The one structural idea that makes it a piece rather than a montage.

---

## Mode 2 — `log`

Turn a folder of clips into something you can actually search.

1. Run `ai-video-analyzer` over every file.
2. For each clip record: a one-line description, shot size, subject, energy (1-5), whether
   the audio is clean, usable in/out points, and tags.
3. Write `FOOTAGE.md` (human) and `footage.json` (machine), using `templates/FOOTAGE.md`.

This is the step everyone skips and the one that pays for itself twice: once on this project
when you can find the shot, and again on the next project when the library already exists.

---

## Mode 3 — `assemble`

Build the **narrative base** — the whole story, in order, ugly.

- No transitions, no music, no titles, no colour. Structure only.
- Pull clips by matching `footage.json` against the doctrine's shot list.
- Emit an EDL, then hand the cutting to `ai-video-editor`.
- Watch it once end to end before touching anything.

If the base does not work, no amount of polish will save it. Say so plainly and go back to
`plan`.

---

## Mode 4 — `critique`

The mode that earns this skill. Grade a rendered cut **against its own doctrine**, not
against taste in general.

1. Read `EDIT-DOCTRINE.md`.
2. Run `ai-video-analyzer` on the cut with timestamps.
3. Report, per beat:
   - does the actual hold length match what the doctrine specified
   - does any shot fail to earn its length
   - where does the pace flatten (constant cut rate is the usual culprit)
   - where does the audio drop, thin out, or fight the picture
   - which doctrine restraints were broken, and how many times
4. Run `bin/gate_audio.py` on the file.
5. Return a **numbered fix list in priority order**. Never a score. Scores are not
   actionable and invite arguing.

Be direct. The user asked to be told what is wrong. Softening it wastes their time.

---

## Mode 5 — `finish`

Only once the base is approved.

- Titles and burned subtitles via `hyperframes`.
- Narration via `ai-voice-audio`, baked into each clip's audio with ducking rather than
  mixed live at playback. One media element per scene is robust everywhere.
- Apply the audio plan, including what gets **removed**.
- **Gates before delivery, always:**
  - `bin/gate_audio.py` — catches silent pieces and level problems
  - one frame rate across the whole timeline
  - captions checked against the actual spoken words, not the script

---

## Hard constraints

These are not preferences. They come from cuts that shipped broken.

- A reaction needs time to land. An action beat does not. Never cut them at the same length.
- Constant cut rate is not pace. **Change** of rate is pace.
- Choose shot size from the conflict, not from a desire for variety.
- Never cut to music with no phrase structure. If the track has no architecture, cut to the
  scene's own audio instead.
- Cap the devices: few match cuts, at most one or two speed ramps, transitions only at
  chapter breaks. Ramps everywhere means ramps nowhere.
- Gate every assembled piece for silence and level before anybody sees it.
- The first version it gives you is never the good one. Plan for the second.

---

## Further reading

The decision hierarchy here is informed by Walter Murch's *In the Blink of an Eye* and by
Ross Hockrow's *Out of Order: Storytelling Techniques for Video and Cinema Editors*
(Peachpit Press). Both are worth owning. Everything in this skill is written independently;
read them for the depth this file deliberately does not carry.
