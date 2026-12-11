# Source channels

The references in this skill are distilled, in our own words, from about 1,505 YouTube
videos (roughly 3.55 million words of transcript) across nine channels. The transcripts
themselves are not part of this plugin; they are third-party content. This file says what
each channel is good for and how to search the private local archive when it exists.

## The channels

| Channel | Videos | What it is | Best for | Watch out for |
|---|---|---|---|---|
| **Wandering DP** (Patrick O'Sullivan) | 343 | A working commercial DP's podcast, live breakdowns of his own jobs and of films and ads, step-by-step lighting lessons | The core method: the five scene types, which side to light from, dark-side key, negative fill, coverage order, window and night setups, working fast on one-day commercial shoots | Older episodes are long podcast conversations; newer ones (2025–2026) are tighter and diagram-driven |
| **In Depth Cine** (Gray Kotzé) | 244 | Explainers on cinematography concepts and breakdowns of how specific DPs and directors shoot | Lenses, formats, aspect ratios, shutter, colour, film vs digital, gear concepts, the style of named DPs and directors | Concept overviews, less about hands-on lighting setups |
| **Cooke Optics** | 194 | Short interviews with feature DPs, lens and format talks, case studies | How named DPs think about lenses, faces, lens character and format; short "lighting tip" clips | Some clips are lens marketing; use the DP's practical points only |
| **Cinematography Database** (Matt Workman) | 122 | Lighting workshops, commercial lighting breakdowns, previsualisation (Cine Tracer, Unreal Engine), gear and trade-show vlogs | Commercial lighting setups with diagrams, previs workflow, large-source "lighting that makes money" | Many vlogs and software videos with little lighting content |
| **Film Roundtable** | 52 | Long moderated conversations with DPs, directors, designers and producers | How top DPs (e.g. Prieto, Cronenweth, Messerschmidt, Papamichael, Wolski, Kuras, Walker) collaborate, prep and make choices | Very long (often 1–2 hours); some panels are about directing or producing, not camera |
| **LiteGear** | 14 | Interviews with DPs and gaffers on big series and features, plus product how-tos | How large productions rig soft LED sources and control them (Mindhunter, Servant, Euphoria, The Mandalorian, Ford v Ferrari) | Several product launch/how-to videos |
| **Rob Ellis** | 76 | Compact, practical lighting tutorials with small kits | Cinematic interiors with 1–3 lights, practicals, RGB bulbs, low-budget tricks | Smaller scale; ideal for low-budget variants |
| **Every Frame a Painting** (Tony Zhou, Taylor Ramos) | 35 | Video essays on film form: staging, camera placement, editing, sound, action and comedy | Why a scene works, alternatives to standard coverage, editing rhythm and emotion; feeds `visual-storytelling-and-staging.md` and the `editing-craft` skill | Not technical lighting, few numbers |
| **Aputure** | 424 | Tutorials, "Cinematography 101" lessons, panels and lighting breakdowns, plus many product videos | Concept tutorials (upstage lighting, contrast ratios, book light, car interiors at night, golden hour), panel talks with gaffers and DPs | Many videos are product launches and promos ("Introduces…"); those were ignored |

## Filmmakers Academy (private subscription)

| Source | Size | What it is | Best for | Watch out for |
|---|---|---|---|---|
| **Filmmakers Academy** (Shane Hurlbut ASC + guest DPs, gaffers, ACs) | ~470 transcripts (~1.4M words) + ~460 lesson PDFs (~0.6M words, with frames and diagrams) | Masterclasses (Night Cinematography, Cinematic Light Quality, Painting with Light, Fix It in Prep, Camera Crew Playbook), courses with on-set breakdowns (Into the Badlands, Fathers and Daughters, Deadfall, Terminator Salvation), gear demos, AC/grip/electric training, Spotlight calls with DPs | Exact numbers on set: CCT recipes, metered ratios, ND maths, 18K/M40 bounce setups, moonlight, day interiors, tech scouts, crew workflow | It's the user's paid subscription: never copy it into the plugin or quote at length. Some older transcripts have no punctuation |

Archive layout (`DOP_FA_DIR`, default `~/Desktop/12 Beba/07_Podcast_Transkripti/Filmmakers Academy/`):
`01_Transkripti_Masterclass_Kursevi/`, `02_Transkripti_Lekcije/`, `07_Rucni_transkripti/`,
`08_PDF_tekst/` are searched; PDFs with frames are in `04_PDF_lekcije_sa_frejmovima/`, lighting
diagrams in `05_Dijagrami_rasvjete_i_slike/`, podcast PDFs in `06_Podcast_PDF_transkripti/`,
captions with timecodes in `03_Titlovi_VTT_sa_vremenom/`. Distilled chapters (Serbian) live in
`00_Bilješke/`.

## How the references used them

- Scene-type, blocking, coverage, window and night files lean on **Wandering DP**, with
  **Rob Ellis** and **Aputure** tutorials for small-kit versions.
- Lens and format files lean on **In Depth Cine** and **Cooke Optics**.
- DP insights and film looks lean on **In Depth Cine**, **Cooke Optics**, **Film
  Roundtable**, **LiteGear** interviews and Wandering DP's film breakdowns.
- Gear files describe practical use from tutorials and gaffer interviews, not marketing.
- Staging and camera placement (`visual-storytelling-and-staging.md`) and the editor's
  `editing-craft` skill lean on **Every Frame a Painting**.

## Searching the local archive

Only some machines have the archive. Default location:
`~/Desktop/12 Beba/07_Podcast_Transkripti/YouTube/`, overridable with the
`DOP_TRANSCRIPTS_DIR` environment variable.

Layout: one folder per channel named `<Channel> - transkripti/`, one `.txt` per video
(line 1 title, line 2 channel · date · duration, line 3 URL, then the transcript), and a
`_SPISAK.md` index per folder with date, duration, word count and link. The `_vtt/` folder
holds raw caption files and is skipped.

Run the search from the `dop-lighting` skill folder:

```
python3 scripts/search_transcripts.py "negative fill"              # any term, ranked by hits
python3 scripts/search_transcripts.py "car" "night" --all          # every term must appear
python3 scripts/search_transcripts.py moonlight --channel "Wandering DP" --limit 5
python3 scripts/search_transcripts.py "Deakins" --titles-only      # match titles only
python3 scripts/search_transcripts.py "two-shot" --channel "Every Frame"  # film form, staging, editing
python3 scripts/search_transcripts.py "book light" --snippets 4 --width 300
python3 scripts/search_transcripts.py "tech scout" --source fa          # Filmmakers Academy only
python3 scripts/search_transcripts.py "practicals" --source wdp         # Wandering DP members only
```

Output per video: title, channel, date, duration, hit count, URL and short snippets.
Exit codes: 0 results, 1 no matches, 2 archive not found (then rely on these references).

Search tips:
- Transcripts are auto-generated captions: search for spoken phrases ("bounce it", "neg
  fill", "the dark side"), and try spelling variants (e.g. "negative fill" and "neg").
- Narrow with `--channel` first (Wandering DP for setups, In Depth Cine for concepts).
- Read the matching transcript around the snippet for detail, then answer in your own
  words; give the title and URL if the user wants to watch it.

## Wandering DP members material (private membership)

The user's paid Wandering DP (Patrick O'Sullivan) membership: 67 members-only YouTube lessons
(The Roadmap #1-#47, the numbered Basics and Classics scenario lessons, the Basics framework
episodes, and the vehicle-scene episode) and 142 "Visual Companion" PDFs, one per podcast
episode, each a real job with frames, plots, fixture lists and stops. All of it was read in full
and distilled into the `wdp-*.md` references. Default location
`~/Desktop/12 Beba/08_Cinematography_Sile/` (`Wandering DP YT/` transcripts with the usual
header, `Wandering DP PDF/_txt/` PDF text, title = file name), override with `DOP_WDP_DIR`.
Search with `--source wdp`. Private material: summarise, never reproduce.

## MasterClass (private subscription)

| Source | Size | What it is | Best for | Watch out for |
|---|---|---|---|---|
| **MasterClass** | 12 courses, ~455k words | Scorsese, Herzog, Cameron, Spike Lee (filmmaking), Lynch (creativity and film), Sorkin, Mamet, the Duffer Brothers, Patterson, Gladwell (writing), LeVar Burton (storytelling, French subtitles) | Directors on camera, staging, set and actors (`masterclass-directors-on-camera.md`); writing craft for the screenwriter (`screenwriting` skill) | Auto-joined subtitles: no speaker names, lines run together. Paid subscription: summarise, never reproduce |

Default location `~/Desktop/12 Beba/07_Podcast_Transkripti/MasterClass/` (`MasterClass -
transkripti/*.txt`: title line, "MasterClass · lang · srt" line, local-file line, then text),
override with `DOP_MC_DIR`. Search with `--source mc`; `--channel` matches the course title.
