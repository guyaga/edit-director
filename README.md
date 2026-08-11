# edit-director

**The judgement layer for video work.** It decides what the film is before anything is
generated, then grades the finished cut against that decision.

Every other video tool is a hand. This is the decision.

Generation is cheap and getting cheaper. Judgement is not. A cut almost never fails because
a shot was badly generated; it fails because nobody decided what the piece was, how long a
beat should hold, or what the ending is.

## Install

```bash
git clone https://github.com/guyaga/edit-director.git ~/.claude/skills/edit-director
```

Restart Claude Code. That is the whole install. To remove it, delete the folder.

## Use it

| Say | It does |
|---|---|
| `plan this video` | writes `EDIT-DOCTRINE.md`, the brief every other tool reads |
| `log my footage` | turns a folder of clips into a searchable library |
| `build the narrative base` | assembles structure first, ugly on purpose |
| `critique my cut` | grades the cut against its own doctrine, returns a fix list |
| `finish this` | titles, narration, then the delivery gates |

Start with **`plan a 30 second video about <your thing>`**. You will be asked a few questions
you probably have not thought about, and the file you get back is worth more than the next
clip you generate.

## What it carries

- **References** on story arc, conflict and shot selection, pacing, rhythm and time, audio,
  and the working process. Each loads only for the decision being made.
- **Templates** for the doctrine and the footage log.
- **`bin/gate_audio.py`** — a silence and level gate. Timed audio filters run against the
  source timeline, not the clip you cut, so pieces can come out silent while a music bed
  hides it completely. This catches that. Run it before anybody sees the cut.

## The rules it enforces

Not preferences. Each one comes from a cut that shipped broken.

- A reaction needs time to land. An action beat does not. Never cut them at the same length.
- Constant cut rate is not pace. **Change** of rate is pace.
- Choose shot size from the conflict, not from a desire for variety.
- Never cut to music with no phrase structure.
- Never trim to hide a glitch. Regenerate it instead.
- Gate every piece for silence before anyone sees it.
- The first version it gives you is never the good one.

## Requirements

Python 3 and ffmpeg on PATH for the gates. Everything else is text.

Works well alongside `ai-video-editor`, `ai-video-analyzer`, `hyperframes` and the Seedance
skills — see [video-studio](https://github.com/guyaga/video-studio) for the full pipeline.

## Further reading

Informed by Walter Murch's *In the Blink of an Eye* and Ross Hockrow's *Out of Order:
Storytelling Techniques for Video and Cinema Editors*. Both worth owning. Everything here is
written independently of them.

MIT © Guy Aga · [bestguy.ai](https://bestguy.ai)
