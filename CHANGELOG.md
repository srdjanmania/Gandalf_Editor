# Changelog

## 1.3.0

- New `editing-craft` skill (Editor): the judgment behind every cut, distilled in our own words
  from Every Frame a Painting (35 videos): selects and eyes, timing emotion, build and release,
  action and comedy cutting, silence, music and sound, therefore/but structure, transitions and
  on-screen text. Plus `masterclass-directors-on-editing.md` (Scorsese, Herzog, Cameron, Spike
  Lee, Lynch, Mamet): logging with !/!!/!!!, frame-level timing, sound subtraction, spotting with a
  composer, source to score.
- Editor agent: new "Before cutting" section (loads editing-craft; house style stays the default
  recipe, its numbers unchanged), 2-4 key cut decisions with reasons in the delivery, a sound-off
  review before export, Skill tool added.
- New `screenwriting` skill (Screenwriter): core method (intention and obstacle, therefore/but,
  scene construction, dialogue and subtext, rewrite passes), short-form translation, and eight
  references distilled from the user's MasterClass courses (Sorkin, Mamet, the Duffer Brothers,
  Patterson, Gladwell, Lynch, Scorsese, Herzog, Cameron, Spike Lee, LeVar Burton; all read in full,
  ~455k words) and Every Frame a Painting: story and structure, scene construction, dialogue and
  voice, character, series development, process and rewriting, filmmaker notes for writers,
  storytelling and performance.
- Screenwriter agent: "Before writing" section, ideas name their intention and turn, beats joined by
  therefore/but, long-form writing (scene, episode outline, treatment, series development); all
  short-form and house-style rules kept.
- DOP: step 0 "Intention and staging" in the method, new `visual-storytelling-and-staging.md`
  (Every Frame a Painting: scene intention, blocking, alternatives to standard coverage, lens and
  eyeline as point of view, movement) and `masterclass-directors-on-camera.md`; new on-set index
  rows; shot lists for the screenwriter start with the scene's intention.
- `search_transcripts.py`: fourth optional archive (`DOP_MC_DIR`) and `--source mc`; Every Frame a
  Painting and MasterClass added to source-channels.md.
- CEO: routes editing-craft questions to the editor and story, script and series questions to the
  screenwriter; a cut problem that is really missing coverage goes to the DOP, a story problem to
  the screenwriter.

## 1.2.0

- `dop-lighting` skill: 10 new deep-dive `references/wdp-*.md` files distilled in our own words
  from the user's Wandering DP members material (Patrick O'Sullivan), all read in full:
  67 members-only lessons (~269k words: The Roadmap #1-#47, Basics and Classics scenario
  lessons, vehicle scene) and 142 Visual Companion PDFs (~329k words of job breakdowns).
  Files: scene scenarios (BOVO with plots), Roadmap foundations, light tools, set workflow and
  career, and six breakdown files with episode indexes.
- SKILL.md: new "Build order and control" method section, on-set index rows and reference
  rows for the new files, third archive documented.
- `search_transcripts.py`: third optional archive (`DOP_WDP_DIR`) and `--source wdp`.
- DOP agent and source-channels.md point to the new material.

## 1.1.0

- Editor: new "House editing style (showcase with presenter)" section, taken from an analysis
  of a finished Premiere edit (XML + export): structure, shot lengths, cutting on the beat
  with the drop on the first montage cut, punch zoom / film burn / speed ramp specs, base
  grade, voice and keyframed music ducking, timeline layout and pre-export checks.
- CEO: the editor's brief now names the editing style, the track and its drop, and the
  music-only breaks.
- Screenwriter: script rules for showcase videos with a presenter (short sentences per
  feature group, presenter sync moments, music-only breaks, one close shot per feature).

## 1.0.0

- `dop-lighting` skill: 14 new deep-dive `references/fa-*.md` files distilled in our own words
  from the full Filmmakers Academy library (682 lessons, masterclasses, interviews and PDFs),
  organised by on-set situation: night exteriors and moonlight, practicals and effects, lighting
  fundamentals and fixtures, lenses and filters, camera movement, blocking and coverage,
  exposure and monitoring, AC and focus, grip and power, DP workflow, DP interviews, shooting
  film, and set techniques. Plus `location-scouting-and-tech-scout.md`.
- SKILL.md: new "On-set questions: which deep-dive file to open" index, and notes for 50 Hz /
  230-400 V countries (flicker-safe shutter angles, power conversion).
- Day interior, day exterior and night/moonlight references extended; gray-moonlight colour
  recipe corrected (camera ~2900K, key/back 3200K, fill 3600K).
- `search_transcripts.py`: second optional archive (`DOP_FA_DIR`) and `--source yt|fa`.
- DOP agent points to the new references.

## 0.4.0

- New `dop` agent (Director of Photography): lighting plans with top-down plots and
  fixture lists, camera positions, lenses, coverage and the look of a scene; look notes
  for the editor's AI shots and look-consistency checks for QA.
- New `dop-lighting` skill: the DOP's method (classify the scene by talent orientation,
  light from the far side, lighting plan workflow with low/high-budget variants) and
  `references/` topic files distilled from about 1,470 cinematography videos, with sources
  cited by title and URL.
- New `scripts/search_transcripts.py` in the skill: searches an optional local transcript
  archive (`DOP_TRANSCRIPTS_DIR`); exits cleanly when the archive isn't present.
- CEO routes lighting, camera, lens, coverage and look questions to the DOP and adds a
  look step after the script.

## 0.3.1 and earlier

- CEO skill with intake, investigator, analyst, screenwriter, editor, QA controller and
  copywriter agents; Premiere Pro and ffmpeg editing modes; own-footage prep workflow.
