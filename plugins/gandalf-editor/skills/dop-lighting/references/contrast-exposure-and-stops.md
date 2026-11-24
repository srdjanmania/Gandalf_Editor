# Contrast, Exposure and Stops

How to pick a key:fill ratio, decide where every element of the frame sits relative to the
face, choose a stop and hold it, use ISO deliberately, and read exposure with false colour,
waveform and a meter. This is step 4 of the plan in SKILL.md ("Exposure and ratio targets")
in detail. Scene classification and key side come first: a ratio means nothing if the key
is on the wrong side of the face.

## Core principles

1. **Contrast is relationships, not brightness.** A scene feels dark because of the gap
   between key and fill, and between face and background, not because the whole frame is
   underexposed. An evenly dim image just looks underexposed.
2. **Expose for what you can't control, light everything else to it.** Windows, sky, a
   street, a lit sign: set the stop so they hold (or blow by the amount you choose), then
   bring the interior and the faces up to that stop with light.
3. **Set the room first, then the face.** Decide the ambient/background level and the stop
   at the start of the setup; the key is placed into that world, not the other way round.
4. **Control contrast with the key, not only with fill.** If the shadows are too deep, you
   can drop the key half a stop and open the lens half a stop: the key reads the same and
   every shadow and the ambient rise by half a stop. Adding a fill light is the slower,
   flatter way to do the same thing.
5. **Lock the stop.** Fix ISO, shutter, frame rate and aperture for the scene; change only
   light levels and ND. Each of those settings also changes noise, motion or depth of field,
   so moving them shot to shot breaks continuity.
6. **Separation comes from steps.** Face, background, window, practical, edge: each should
   sit at a deliberately different level. If two neighbouring areas land on the same value,
   they merge.
7. **The monitor must look like the final image.** Expose through the show LUT, not the log
   picture, and make it look finished on set. Directors and clients judge what they see.

## Stops and ratios

Each stop doubles or halves the light. Ratio = 2^(stops between key and fill).

| Key vs fill | Ratio | Meter example (key T2.8) | Typical use |
|---|---|---|---|
| 0.5 stop | ~1.5:1 | fill T2.4 | Beauty, broad comedy, product, "everyone looks good" |
| 1 stop | 2:1 | fill T2 | Bright commercial, sitcom, upbeat corporate |
| 1.5 stops | ~3:1 | fill T1.7 | Naturalistic day interior, soft drama |
| 2 stops | 4:1 | fill T1.4 | Drama, most feature dialogue, dusk/evening |
| 3 stops | 8:1 | fill T1 | Night interior, thriller, noir-leaning |
| 4+ stops | 16:1 and up | fill below T1 / unreadable | Noir, horror, single-source; shadow side holds only a hint |

These agree with SKILL.md (about 2:1 bright, 4:1 drama, 8:1+ noir). The nuance from Wandering
DP: do not treat any published table as your recipe. Spend one day at a rental house with a
stand-in and build your own: key, fill, backlight and room ambient, each bracketed from −3 to
+3 stops around the key (skip combinations where fill exceeds key). Grade them on a laptop,
pick the five or so you like for "moody", "high-key", "night" and so on, and memorise those
numbers. After that you can call them to a crew ("key plus one, background minus two") and
spot instantly when a setup drifts.

## Where everything sits relative to the face

Use the lit side of the face as 0. Targets, combining SKILL.md with the sources:

| Element | Typical level vs face key | Notes |
|---|---|---|
| Window in frame, day | +1 to +3 | Keep detail in curtains/sheers; a bare window seen through the lens can jump 2 stops hotter than the same window behind a sheer |
| Window out of frame used as source | Anything, even fully blown | It only has to push level into the room |
| Sheer or curtain catching sun | about 0 to +1 | Pull a two-stop sheer across if it reads too hot |
| Practical bulb/shade | Shade glowing, just past clip at the bulb | Dim, swap bulbs, add ND or diffusion inside the shade |
| Background wall, day | −1 to −2 | Darker for drama; never one flat grey value |
| Background, night | −2 to −4, with small highlights | "Salt and pepper": a few bright points make the dark read darker |
| Fill side of face | −1 to −3 (ratio above) | |
| Edge/backlight | +1 to +2 | Hotter on dark hair, less on bald heads and noses |
| Deep shadows | −4 to −5 | Something should still be in them unless the look is crushed blacks |

Geoff Boyle's way of thinking in zones (Ansel Adams' system) is a compact version of the
same table: mid grey is zone 5, the lit side of a light-skinned face about 6, the shadow side
about 3.5; highlights must stay under 9 for the display, and anything below 1 is gone. Keep
that balance and you know where you are without a waveform.

## Choosing and holding a stop

1. Set ISO (see below), shutter (180° / 1/48 at 24 fps) and frame rate. Leave them.
2. Pick the shooting aperture for the look: depth of field, lens sweet spot, focus puller's
   reality. A 75 mm at T1.3 on a moving actor is a focus nightmare; if the background
   blur barely changes at T4 because of distance, stop down.
3. Read the thing you can't control (window, sky, background) and close the iris until it
   sits where you want it. Suppose that reads T8 and you want to shoot at T2.
4. Add the difference as ND: T8 to T2 is 4 stops = ND 1.2 (0.3 per stop; 6 stops = ND 1.8).
5. Light faces and the interior to T2. If the background should be 2 stops over the face,
   and it reads T16 on the iris at your ISO, the face key needs to meter T4 at the same ISO
   (Wandering DP's "crank the iris" shortcut: use the lens as your meter).
6. Lock it. If something changes, change light or ND, not the stop.

For pre-production, Matt Workman's exposure formula converts stop to required light:
`lux = C × N² ÷ (t × ISO)`, with C = 250 for a flat-disc incident meter and t = shutter time.
At ISO 800, 24 fps, 180°: T1 needs about 15 lux, T2.8 about 117 lux, T16 about 3,840 lux.
Open shade is around 20,000 lux, direct sun around 100,000. Doubling frame rate doubles the
light needed. With fixture photometrics you can work out how far a lamp can sit before
the shoot.

## ISO: native, dual base and the "ISO trick"

On log/raw cinema cameras, changing ISO (EI) does not change how much light the sensor
gathers. It changes where middle grey is placed, which moves stops between highlights and
shadows. Raising ISO gives more headroom above grey and less below; lowering it does the
opposite. Dual-base cameras have two native gains (for example 400 and 3200 on the
Blackmagic Pocket 6K Pro); use the low one when you have light, the high one for real low
light, and check the manufacturer's chart of stops above/below grey for each EI.

**The trick (Wandering DP), in both directions:**

| Situation | Move | Why |
|---|---|---|
| Bright exterior, sky/white walls clipping | ISO **up** (e.g. 1600 or 2500 on an 800-base Alexa), then stop down or add ND to keep your stop | Less light reaches the sensor, so more highlight stops survive, while the monitor still looks normal |
| Dark interior/night, shadows empty and noisy | ISO **down** (e.g. 400 or lower), then add light or open up | More light on the sensor builds a "fat toe": real information in the darks instead of a noisy black slab |

Rob Ellis showed the dark-scene version: on the Pocket 6K Pro, ISO 100 places about 9.5
stops below grey versus 7.5 at ISO 400. He lit an 8:1 night ratio at ISO 400, dropped to
ISO 100, raised both lights until the meter read the same T-stops again, and got the same
picture with clean shadows. In effect that is exposing to the right, but the monitor shows
the intended dark image throughout.

Nuance on "expose to the right": Wandering DP says he never shoots an image that looks
over-bright on the monitor and fixes it later, because on commercials the on-set image sells
the shot and someone else may grade it. The ISO trick gives most of the technical benefit
(more light on the sensor in dark scenes) without that downside. On the newest sensors
(Alexa 35 class) the trick matters much less.

Rule of thumb from "Where to Stop": if you control every source at night and can light for
800, you can light for 400. Do it, especially in raw, unless you deliberately want the
noise texture baked in.

## Reading exposure: the tools

| Tool | What it tells you | How DPs use it |
|---|---|---|
| **False colour** | Brightness zones painted on the image | The fastest check for skin, clipping and crushed blacks. Learn your monitor's legend: on ARRI's scale green ≈ 18% grey (~38–42%), pink ≈ one stop over grey (typical light-skin key), yellow = about to clip, red = clipped, purple = crushed. Other brands use other colours and bands |
| **Waveform** | Brightness (0–100 IRE) plotted across the frame width | Shows *where* in the frame something is too hot or too dark; good for evenness (cycs, green screens) and windows |
| **Incident meter** | Light falling on the subject, as the stop for neutral grey | Ratios between lights (block the key, read the fill), matching setups, pre-lighting without camera |
| **Spot meter** | Brightness of a specific surface | Windows, sky, practicals, background walls relative to the face |
| **Your eye** | Contrast impression | Squint at the set (Geoff Boyle); it compresses the scene toward what the camera sees |

Practical notes:
- An incident reading at the face places lighter skin above grey and darker skin below it.
  That is an average, not a rule; where skin goes is a creative decision. Monitor-based
  guides from Aputure put skin around 50–70 IRE on a Rec.709 display depending on skin tone;
  moodier work sits lower on purpose.
- Read false colour and waveform through the show LUT or Rec.709, never on the flat log
  image, which hides over- and underexposure until the grade.
- Uncalibrated or dim monitors lie, especially outdoors. Trust the tools, then the screen.

## Skin versus highlights

- Default: protect large highlights. Close down until big bright areas keep colour and
  detail, then bring shadows up with light, and bring hot areas down with nets, ND gel on
  windows or dimmers on practicals.
- Small blown areas are acceptable when they are natural sources: a window edge, a bulb, a
  flame, a specular glint. Film rolls these off more gracefully than digital; a highlight
  roll-off filter or the grade can soften digital clipping.
- When skin and highlights cannot both be held, decide what the scene is about. A face in
  front of a blown window is fine in a dream or a memory, wrong in a dialogue that needs
  the window's view.

## Black and white as a flat-light test

Switch the monitor to monochrome. Colour and production design no longer carry the image,
so you see whether there is any shape: light side, dark side, light background behind the
dark side of the face. If the face and the wall go to the same grey, the ratio or the
separation is missing. Wandering DP notes that black and white is usually lit crunchier
than colour for exactly this reason: values are all you have. Justin Jones (on Aputure's
B&W lesson) adds: make the most important thing the brightest, and flag the background down
when the frame flattens.

## Why low-budget footage looks flat (and fixes)

| Cause | Fix |
|---|---|
| Light, camera, talent in one line (front light) | Move the light or turn the actor so it is light, talent, camera: key from the far side |
| Lighting the room from inside with small units | Light from outside through windows, or turn and face the corner you control |
| Looking at bright windows you can't match | Shoot away from them, or schedule for when that side is in shade |
| Nothing between lens and subject, flat wall behind | Add foreground, pull talent off the wall, open a door to a lit room behind |
| Shallow focus on top of a flat background ("double flatness") | Stop down a little and build real depth in the set |
| Everything at one level, even with a slash on the wall | Build a gradient: a hot spot, mid values, a dark edge |
| Too much fill/bounce, no neg | Kill bounce, add black on the shadow side |
| Dark scene at high ISO: empty, noisy blacks | ISO down, more light, small practicals in the background |

Plan the farthest layers earliest: what is outside the window or down the street can only
be changed weeks out (location, angle, sun time); the light on the face can be changed on
the day. And accept the exception: a retail ad that only needs the product and a smiling
face will look flat, and that is what the client paid for.

## Step by step: setting exposure for a scene

1. Classify the scene and set the key side (SKILL.md steps 1 and 2).
2. Identify the uncontrollable levels (windows, sky, signage) and decide how far over the
   face they sit.
3. Choose ISO: up for bright exteriors with clipping risk, down for controlled dark scenes.
4. Choose the shooting stop; put the difference into ND.
5. Rough in all lamps, then balance. The image usually looks wrong until the last minutes of
   balancing; that is normal.
6. Meter or false-colour the key, fill, background, practicals and edge. Compare with your
   ratio recipe.
7. Check in monochrome. Fix merges with neg, a background highlight or a ratio change.
8. Lock ISO, stop and ND. Write the numbers into the look rules for later setups.

## Example: night interior, 8:1, one practical

```
   back wall (dark paper)
   [lamp on wall: bulb at full, blown]   tube above lamp (between key and fill level)
          .
             TALENT  ---> looks camera left
            /     \
   KEY (hard, upstage,            FILL (soft, above/behind camera)
   camera left of eyeline)
                     CAM
```

- ISO 100 for clean shadows (lit at 400 first, then both lights raised to the same readings).
- Key T2.8, fill T1 = 3 stops = 8:1.
- Practical bulb deliberately clipped; the wall near it a little over the fill level, so the
  key reads as motivated by "a lamp somewhere".
- Dark wardrobe and dark frames on the wall add more steps of contrast.

## Common mistakes

- Asking for a "correct" ratio instead of knowing what your own ratios look like.
- Exposing the face first and discovering the window is nuclear when the frame widens.
- Filling shadows with a light when dropping the key and opening up would be cleaner.
- Changing ISO or stop between setups of the same scene.
- Judging exposure on log or on a dim monitor in daylight.
- Raising ISO in the dark "because it's dark" and getting empty, noisy blacks.
- Hard light from a tiny unit very close to the face: hot spot and fast fall-off; move it
  back or make it bigger.
- Huge black areas with nothing in them, and no highlight to anchor the dark.

## Sources

- The ISO Trick Everyone Misunderstands (Wandering DP) — https://www.youtube.com/watch?v=x-JQ2D3EyQI
- Lower Your ISO in the Dark (Yes, Really) (Wandering DP) — https://www.youtube.com/watch?v=EqrlTiZPRgU
- Black & White Exposes Flat Lighting (Wandering DP) — https://www.youtube.com/watch?v=f7Q95NakwM8
- Why Low Budget Footage Looks Flat (Fix It Early) (Wandering DP) — https://www.youtube.com/watch?v=0BQDAPO4AUc
- Stop Asking for Lighting Ratios (Do This Instead (Wandering DP) — https://www.youtube.com/watch?v=wVELhl3oaW4
- Cinematography Breakdown - Where to Stop (Wandering DP) — https://www.youtube.com/watch?v=KCdPVw8IrGM
- Cinematography Breakdown - Expose for the Windows (Wandering DP) — https://www.youtube.com/watch?v=03XFt0gexDM
- You Asked, I Answer: Do you expose to the right? (Wandering DP) — https://www.youtube.com/watch?v=HTjSLSDj4A4
- Why Your Commercial Looks Flat (and That's Fine) (Wandering DP) — https://www.youtube.com/watch?v=gA-9_D6JStw
- Double Flatness Killed This Volume Ad (Wandering DP) — https://www.youtube.com/watch?v=wC8y_VN_GIE
- The Toe of Exposure - A Cinematography Breakdown (Wandering DP) — https://www.youtube.com/watch?v=ujF_xtFzHsI
- Controlling the Contrast - A Cinematography Breakdown (Wandering DP) — https://www.youtube.com/watch?v=j1idQYjzq9Y
- Commercial Breakdown - The Living Room of Darkness (Wandering DP) — https://www.youtube.com/watch?v=WUgYNlqmWLU
- Cinematography Breakdown - Crank the Iris (Wandering DP) — https://www.youtube.com/watch?v=bdvNR_u7eUE
- Stop Pushing Light at Your Spec Ads (Wandering DP) — https://www.youtube.com/watch?v=Y2YOEZGKPD4
- How Cinematographers Set Their Exposure (In Depth Cine) — https://www.youtube.com/watch?v=f8Ame_LJDOU
- How to Light and Expose for Darkness (Rob Ellis) — https://www.youtube.com/watch?v=AVGx-LCvSFE
- The Exposure Formula Explained (Cinematography Database) — https://www.youtube.com/watch?v=up2Y4YYgyfY
- Digital Sensors and Dynamic Range (Part 1) || Spotlight || Geoff Boyle (Cooke Optics) — https://www.youtube.com/watch?v=iPHDpy9PcLA
- Digital Sensors and Dynamic Range (Part 2) || Spotlight || Geoff Boyle (Cooke Optics) — https://www.youtube.com/watch?v=o3tPzst7PgM
- How to Use FALSE COLOR in 2 Minutes (Aputure) — https://www.youtube.com/watch?v=JwrwsjO7Cww
- 7 Times You Should DEFINITELY Be Using FALSE COLOR (Aputure) — https://www.youtube.com/watch?v=sfTAzwnINT8
- How To Use a WAVEFORM MONITOR in 2 Minutes (Aputure) — https://www.youtube.com/watch?v=EpksdNGlCpk
- Cinematic Lighting 101 | How to Light Black and White (Aputure) — https://www.youtube.com/watch?v=vKM0R_sRa2I
