# Audio — the half of the film nobody looks at

Most people judge a cut with their eyes and lose it with their ears. Audio is where amateur
work is exposed fastest, and it is the cheapest thing to fix.

## The layers

1. **Ambience** — the sound of the place. Its absence is what makes a cut feel like clips
   rather than a scene.
2. **Room tone** — the specific silence of a location. Record or generate it, then use it to
   bridge dialogue edits. It is the glue that makes a chopped conversation sound continuous.
3. **Dialogue** — carries the information. Everything else serves it.
4. **Effects** — sell physicality. They can be exaggerated well past realism before anyone
   notices, and they usually should be.
5. **Music** — the last thing to add and the first thing to suspect.

## Justify what is heard

If a sound appears with no visible source, the viewer looks for the source instead of
watching the scene. Either show the cause or remove the sound. This is also a tool: an
unexplained sound is genuine tension, but only if you meant it.

The reverse is stronger and underused: **strip the ambience entirely** for a beat. Sudden
absence of sound reads as shock, memory or dissociation, and it costs nothing.

## Music

Four working rules:

1. **Music must have architecture.** Intro, build, drop, breakdown. If a track is a flat
   texture with no phrase structure, you cannot cut to it, because there is nothing to cut
   *against*. This is the single most common failure with generated music.
2. **Cut to the phrase, not the beat.** Chapter changes belong at phrase boundaries, usually
   every eight bars. Snapping every cut to a beat produces a music video, not a film.
3. **Music supports a decision that already exists.** If a scene only works once the music
   arrives, the scene does not work. Test every sequence muted.
4. **Be willing to delete all of it.** Native scene audio frequently beats a generated score.
   Try the cut with no music before assuming it needs some.

## Practical rules that prevent shipped faults

- **Bake narration into each clip's audio** with ducking rather than mixing two live
  elements at playback. One media element per scene is robust everywhere; a live mix is not.
- **Cut on loud sounds.** An impact, a door, a laugh — a cut placed on a transient is nearly
  invisible. A cut placed in silence is audible.
- **Overlap audio across the cut.** Bringing the next scene's sound in slightly before its
  picture pulls the viewer forward. This one technique makes an edit feel professional more
  than any transition.
- **Level before delivery.** Always. See below.

## The trap that costs whole delivery cycles

Timed audio filters run against the **source** timeline, not against the piece you cut out of
it. So if you seek into a clip and apply a fade, every piece taken from later than the fade's
start can come out silent, and a music bed will mask it completely.

Two defences, use both:

1. Cut with input-side seeking so filters see the clip starting at zero, or trim inside the
   filter graph before any timed filter runs.
2. **Gate every piece for silence and level before assembly.** `bin/gate_audio.py` does this.
   Run it. It takes seconds and it catches the fault that is otherwise invisible until
   somebody watches on headphones.
