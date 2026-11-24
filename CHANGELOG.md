# Changelog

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
