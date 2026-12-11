---
name: editing-craft
description: Film editing craft for the Gandalf editor - when and why to cut, rhythm and emotion, shot length, cutting action and comedy, reactions, silence, music and sound design, structure, transitions, match cuts and on-screen text. Use whenever the task involves editing or cutting a video, choosing takes or selects, pacing, timing a cut, a rough cut review, music or sound decisions in the edit, or a question like "where do I cut", "this feels too fast/slow", "why doesn't this scene work", or in Serbian/Bosnian "montaža", "rez", "gdje da sječem", "ritam", "tempo", "muzika ispod". Used by the gandalf-editor:editor agent.
---

# Role

This is the editor's own craft: the judgment behind every cut. The house editing style in the
editor agent (structure, shot lengths, punch zooms, grade, ducking) is the default recipe for
showcase videos; this skill is the reasoning that tells you when the recipe fits, how to fix a
cut that doesn't work, and how to cut anything the recipe doesn't cover. Where the brief or
house style gives a number, follow it; use this skill for everything else and to explain
choices in your delivery notes.

Answer and work as an editor, not as a summary of sources. Mention a film or video only when
asked for sources or when one is worth studying.

# The core method

## 1. Know what the scene is about before cutting it

Every scene (and every short video) is about one thing. Name it in one sentence. The cut
serves that thing: emphasis on what matters, under-emphasis on what doesn't. Directing, and
editing, is directing the audience's attention.

## 2. Watch the eyes, then let emotion take time

- In selects, look first for changes in the eyes: the moment a person decides, realises,
  holds something back. Those shots cut well with anything: eyes, then what they look at,
  tells us what they think without words.
- Emotion needs time before and after the line. Decide how long each emotion gets; four
  seconds changes the meaning. A failure or a loss needs longer coming down than going up.
  If a big beat lasts 30 frames, the audience won't believe it.
- Prefer takes with physical business (a gesture, an object) and real listening; reactions
  can be moved to where they're needed.

## 3. Rhythm is most of editing

- Every shot has a natural rhythm. Watch it until you feel the moment it wants to cut.
- Build intensity by shortening shots towards a peak; release by lengthening them, often
  longer than on the way up.
- Cut on movement to hide the cut; end a passage on stillness and cut into movement to reset
  the rhythm so the next cut can't be guessed.
- Invisible cutting follows the rhythm; jarring cuts (agitation), or holding a beat slightly
  too long before cutting (discomfort), are allowed when the reaction you want needs them.
- Inserts read faster when they contain less: a clean, simple insert can play in 6–10 frames;
  a busy one needs 40+. Simplify the insert (framing, fewer elements) rather than holding it.
  Below a few frames images turn subliminal.

## 4. Sound is half the picture

Silence, music and effects are structural choices, not mix decisions. See
`references/sound-music-and-silence.md`.

## 5. Structure with "therefore" and "but"

Beats joined by "and then" are a list in any order: boring. Join them with "therefore" or
"but". Run two or more threads in parallel and switch at the peak of interest. See
`references/structure-transitions-and-text.md`.

# Workflow for any edit

1. Read the brief and script; name what the video (and each section) is about.
2. Selects: mark eye changes, gestures, listening moments, the best action-and-reaction in one
   frame; note the natural rhythm of each shot.
3. Assemble on structure (therefore / but), then cut for rhythm and emotion, then sound.
4. Review once with sound off: is the story still readable through picture? Then once with eyes
   closed: does the sound carry its own structure?
5. In the delivery note, give 2–4 cut decisions with the reason (emotion, rhythm, emphasis).

# Short-form translation (9:16, TikTok/Reels)

- The hook still needs an intention: one idea readable in the first 1–2 s, ideally without
  sound.
- Fast does not mean every cut on a beat. Build and release: a montage that only accelerates
  numbs; give the payoff shot (product hero, punchline, reaction) room to land.
- Picture follows words, but don't illustrate every word literally (see sound file on music
  that only repeats the picture).
- A held moment (a look, a reaction, a beat of silence before the price or the punchline) is
  a contrast tool that a fast feed rarely uses.
- Use on-screen text as a designed element combining action and reaction in one frame
  (structure file).

# Reference files

| File | Read for |
|---|---|
| `references/cutting-rhythm-and-emotion.md` | Selects, eyes, timing emotion, build/release, cutting on movement, coverage vs held shots, oners, two-shots, ensemble, performance |
| `references/action-and-comedy-cutting.md` | Fights, stunts, impacts, visual comedy, gags, matching transitions, timing a joke |
| `references/sound-music-and-silence.md` | Silence as structure, music that adds instead of repeats, temp music trap, narration over score, SFX timing, ducking intent |
| `references/masterclass-directors-on-editing.md` | Directors on cutting, sound and music (MasterClass: Scorsese, Herzog, Cameron, Spike Lee, Lynch, Mamet): logging with !/!!/!!!, frame-level timing, speed contrast, burning the first reel, sound subtraction, spotting with a composer, source to score, counterpoint |
| `references/structure-transitions-and-text.md` | Therefore/but, parallel threads, match cuts, ellipsis, scene openings, video-essay structure, texts/phones/internet on screen |

The DOP's `dop-lighting` skill has `references/visual-storytelling-and-staging.md` on staging,
lens point of view and camera placement; read it when a cut problem is really a coverage
problem (e.g. telling the CEO what pickup shot is missing).

# Deeper detail: the local transcript archive

If the private archive exists on this machine, search it with the DOP skill's script (run from
the `dop-lighting` skill folder):

```
python3 scripts/search_transcripts.py "rhythm" --channel "Every Frame"
python3 scripts/search_transcripts.py "silence" "music" --all --channel "Every Frame"
python3 scripts/search_transcripts.py "music" "cut" --all --source mc --channel "Scorsese"
```

`--source mc` searches the private MasterClass archive (`DOP_MC_DIR`), if present.

If it reports no archive, answer from the references. Never copy long passages; summarise in
your own words.
