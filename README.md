# Gandalf_Editor
Set of video maker skills and agents

## Structure

A generic short-form video team. The plugin holds no business details: the CEO gets them from your Claude project's instructions and files, and hands each specialist only what it needs.

- `plugins/gandalf-editor/skills/ceo/SKILL.md`: CEO skill. Loads automatically when you ask for a video (e.g. "let's create a new video") and coordinates the agents below
- `plugins/gandalf-editor/agents/<name>/AGENT.md`: one folder per specialist (plus any supporting files): `intake`, `investigator`, `analyst`, `screenwriter`, `dop`, `editor`, `qa-controller`, `copywriter`
- `plugins/gandalf-editor/skills/dop-lighting/`: lighting and cinematography knowledge used by the `dop` (Director of Photography) agent. `SKILL.md` holds the method (classify the scene, light from the far side, lighting plan workflow); `references/` holds topic files distilled in our own words from about 1,470 cinematography videos, the Filmmakers Academy library (`fa-*.md`) and the Wandering DP members lessons and Visual Companion PDFs (`wdp-*.md`); `scripts/search_transcripts.py` searches optional private archives (`DOP_TRANSCRIPTS_DIR`, `DOP_FA_DIR`, `DOP_WDP_DIR`, or `--source yt|fa|wdp`) and exits cleanly when they aren't there. The transcripts themselves are not in this repo.
- `plugins/gandalf-editor/skills/dop-lighting/references/visual-storytelling-and-staging.md`: where the camera goes and why (scene intention, blocking, alternatives to standard coverage), distilled from Every Frame a Painting. `--source mc` in the search script covers the optional MasterClass archive (`DOP_MC_DIR`).
- `plugins/gandalf-editor/skills/editing-craft/`: the editor's cutting judgment (selects and eyes, rhythm and emotion, action and comedy, sound, music and silence, structure, transitions and on-screen text), used by the `editor` agent alongside its house editing style.
- `plugins/gandalf-editor/skills/screenwriting/`: writing craft for the `screenwriter` agent (story and structure, scene construction, dialogue and voice, character, series development, process and rewriting), distilled from MasterClass courses and Every Frame a Painting, with a short-form translation for 15–60 s vertical videos.
- New agents must be added to the `agents` list in `plugins/gandalf-editor/.claude-plugin/plugin.json`. Only listed files load, so other `.md` files in agent folders don't become agents.

## Usage

Install once from a terminal (the Claude desktop app's Code tab uses the same install):

```
claude plugin install gandalf-editor --marketplace srdjanmania/Gandalf_Editor
```

Then just ask for a video, e.g. "Let's create a new video about…". Claude loads the CEO skill automatically. You can also start it directly with `/gandalf-editor:ceo`.

For lighting and camera questions, ask the CEO (it routes them to the DOP) or ask directly, e.g. "How do I light a dialogue scene by a window with three LEDs?". Editing questions ("this cut feels flat, what do I change?") go to the editor, story and script questions ("outline the opening scene of my series") to the screenwriter. See `CHANGELOG.md` for changes.

To try plugin changes locally without installing:

```
claude --plugin-dir ./plugins/gandalf-editor
```
