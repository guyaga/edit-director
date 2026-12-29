# Edit Director

**What it makes:** the editor's and director's judgement for any video you make with AI or a camera.
Before anything is generated it writes the plan (`EDIT-DOCTRINE.md`): what the piece is about, the beats
and where they turn, and a shot list in real film vocabulary. After you cut, it grades the edit like a
professional editor: every cut scored on Walter Murch's rule of six, the scene turns checked, the rhythm
measured, the audio gated, and a numbered fix list with the reason for each fix.

The rules come from the craft books (Murch, Dmytryk, Pearlman, Block, Katz, Mascelli, Mamet, Lumet,
Eisenstein, McKee), summarised in our own words in `references/sources.md`.

## What you need

| Need | Why | Cost |
|---|---|---|
| Claude Code | runs the skill | your plan |
| ffmpeg + ffprobe on PATH | cut detection, audio gate, frame sheets | free |
| Python 3 | the two checking tools in `bin/` | free |
| Optional: a video analyzer skill (e.g. `ai-video-analyzer`, Gemini key) | timestamps, speech, on-screen text | Gemini free tier |
| Optional: the `cinematic-bible` skill | shot techniques and prompt phrases for each planned shot | free |

No API key is needed for planning or critique.

## Install (paste into Claude Code)

```
Install the edit-director skill: clone https://github.com/guyaga/edit-director into ~/.claude/skills/edit-director
(on Windows: %USERPROFILE%\.claude\skills\edit-director). Then check that ffmpeg, ffprobe and python run,
and tell me in plain words what is missing and how to install it.
```

Missing ffmpeg? Windows `winget install Gyan.FFmpeg`, Mac `brew install ffmpeg`, Linux `sudo apt install ffmpeg`.

## First requests to try

- "Plan a 30 second vertical ad for my product, with a shot list."
- "Critique my cut: `final.mp4`." (it measures, looks, scores and gives a fix list)
- "Why does this edit feel flat?"
- "Is this ready to deliver?"

## The tools inside

- `references/directors-questions.md`: the questions a director answers before shooting (plan mode).
- `references/shot-vocabulary.md`: sizes, angles, moves, composition, and the shot-list row format.
- `references/critique-checklist.md`: the rule-of-six rubric per cut, Dmytryk's checks, scene turns, report format.
- `references/rhythm-checks.md` + `bin/cut_rhythm.py`: shot lengths, cut rate, measurable rhythm flags.
- `references/ai-video.md`: generated shots, continuity across generations, shots per idea, Reels/TikTok retention.
- `bin/gate_audio.py`: catches silent or badly levelled renders.

```bash
python bin/cut_rhythm.py cut.mp4 --short-form
python bin/gate_audio.py cut.mp4
```

## Updating

`cd ~/.claude/skills/edit-director && git pull`
