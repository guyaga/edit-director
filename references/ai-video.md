# AI video: directing and editing generated shots

Generated footage breaks the assumptions of classic editing: every clip arrives at a uniform length,
dense with motion, with no coverage and no continuity between takes. The principles still hold; these
are the adjustments.

## Generated shots

- **One idea per generation** (Mamet's uninflected shot). A prompt that asks for a whole scene returns
  one unchangeable take. Ask for the shot, not the scene.
- **Generate the coverage**: the same moment as a wide, a medium and a close, with identical wardrobe,
  light and time of day. Two sizes of one beat give you a cut; one clip gives you a montage.
- **Write the motion as an action with an end** ("she turns and stops at the window"), so the clip has a
  natural out point for the cut. Endless drifting motion gives no cut point (Dmytryk: cut in motion,
  but the motion must have a shape).
- **Ask for 1-2 s of handle** at both ends: clips start and stop stiffly. Trim into the move.
- **Never trim to hide a glitch** (the core rule): regenerate. Morphs and melts are seen even when short.
- **Native audio** from the model is a scratch track; replace or rebuild it in the mix.

## Continuity across generations

- Lock references: the same character and product reference images, the same style reference, the
  same lighting and lens words in every prompt. Keep a "continuity bible" line pasted into each prompt.
- Plan screen direction and the action axis on the storyboard (Mascelli); models will happily flip them.
  Check the 2D plane on every cut of a chase or a dialogue.
- First and last frame control: generate the end frame of shot A, use it as the start frame of shot B
  for a match cut or a continuous move.
- Colour and light drift between generations: grade them together at the end, and prefer cutting
  between shots made in the same session or with the same seed and references.
- Log every generation (`log` mode) with its prompt and seed, so a good shot can be re-made in another size.

## How many shots per idea

| Beat type | Shots | Why |
|---|---|---|
| Hook / first 2 s | 1-2, generate 3-4 candidates | the most-watched seconds; pick the strongest |
| Explanation beat | 1 shot, or 2 (wide + detail) | one idea, one picture; the narration carries it |
| The turn / reveal | 2-3 (setup, reveal, reaction) | the turn needs a reaction to land |
| Product or proof | 2 (context + close detail) | the proof shot is the one people skip |
| Ending | 1, held | land on an image, not a summary |

Budget rule: generate about 1.5x the shots you plan to use, all at draft resolution, then upscale or
re-render only the selects.

## Short-form retention (Reels, TikTok, Shorts)

- **The first second decides.** Open on motion or a surprising image, never a logo or a blank. The
  inciting moment is in the first 2 s; the hook line is spoken or written by second 2.
- **Vertical 9:16, sizes one step tighter**: a medium on a phone reads like a wide. Keep the subject in
  the centre 60% (interface overlays cover the edges and the bottom fifth).
- **Sound off by default**: burned-in captions, and pictures that tell the story without the voice.
- **Change something every 1.5-3 s** (a cut, a move, a caption, a sound), but vary the interval: a
  constant rate still flattens (R1). Quick, quick, hold applies at reel speed too.
- **One idea per piece,** one action at the end, said or shown once.
- **Loop**: an ending that flows back into the opening frame earns rewatches.
- **The turn by the middle**: retention graphs dip where nothing new arrives; place the gap there.
- Check against the platform's safe areas before delivery.

## Critique additions for AI cuts

- Uniform shot lengths (R2) and constant rate (R1) are the default failure: fix them first.
- Look for: morphing hands and faces, text that changes, objects that appear or vanish across a cut,
  physics that is "almost right", eyelines that don't meet.
- Score the eye-trace on every cut: generated shots put the subject wherever they like.
