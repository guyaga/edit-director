# Edit Director

**What it makes:** the editor's and director's judgement for any video you make with AI or a camera.
Before anything is generated it writes the plan (`EDIT-DOCTRINE.md`): what the piece is about, the beats
and where they turn, and a shot list in real film vocabulary. After you cut, it grades the edit like a
professional editor: every cut scored on Walter Murch's rule of six, the scene turns checked, the rhythm
measured, the audio gated, and a numbered fix list with the reason for each fix.

The rules come from the craft books (Murch, Dmytryk, Pearlman, Block, Katz, Mascelli, Mamet, Lumet,
Eisenstein, McKee), summarised in our own words in `references/sources.md`.

## At a glance

- **What it makes:** a written plan for a video before anything is generated (`EDIT-DOCTRINE.md`: what it is about, beats, a shot list), and after you cut, a graded critique with every cut scored and a numbered fix list.
- **Good for:** planning a 30 second ad or reel with a shot list; finding out why a cut feels flat; logging footage into a usable library; a last check before delivery.
- **Models and tools:** Claude's own judgement with rules from the editing craft books, ffmpeg and ffprobe (cut detection, frame sheets, audio gate), two Python checks in `bin/`. Optional: a video analyzer skill (`ai-video-analyzer`, Gemini) for timestamps and speech, the `cinematic-bible` skill for shot techniques.
- **What you need:** ffmpeg and ffprobe on PATH (Windows `winget install Gyan.FFmpeg`, Mac `brew install ffmpeg`, Linux `sudo apt install ffmpeg`) and Python 3. No API key needed for planning or critique.
- **Cost:** free (the optional video analyzer runs on the Gemini free tier).
- **Time:** a plan or a critique in a few minutes.
- **Works with:** storyboard-studio (reads the doctrine next), ai-video-analyzer, and the shot, voice and title skills that follow the plan (seedance, kling, happy-wan, ai-voice-audio, ai-video-titles).
- **Install:** Members: copy the install prompt from the skill's page at guyaga.club. Or by hand: `git clone https://github.com/guyaga/edit-director ~/.claude/skills/edit-director`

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

---

Made by Guy Aga for **Sparta by Guyaga**, the Hebrew-first AI club at https://guyaga.club. Members get the step-by-step video for this skill, the courses, hourly AI news and the community.
