# Colour Temperature and Mixed Light

How to choose a white balance, use warm/cool contrast for depth, gel and match sources,
handle daylight plus tungsten, light night and moonlight, use RGB fixtures with restraint,
judge fixture colour quality, and keep colour consistent from set to grade. In SKILL.md terms
this is "colour temperature contrast" and part of "consistency": decide the colour rules once
and hold them for every setup.

## Core principles

1. **One white balance per scene, chosen on purpose.** The camera's Kelvin setting is a
   creative control, not a correction. Pick it from the dominant motivated source (or a
   deliberate split between two) and leave it.
2. **Colour must follow motivation.** A warm key needs a warm reason (lamp, fire, low sun);
   a cool fill needs a cool one (sky, window at dusk, moon, screen). If the audience can't
   connect a colour to a source, it reads as a movie light.
3. **Real light is mixed.** Sun is close to neutral, open sky is blue, bounce off the ground
   or walls takes on their colour. Recreating that mix is what makes artificial daylight
   believable; one temperature everywhere looks like a set.
4. **Warm against cool gives depth even when values are close.** Put contrasting colours in
   different planes (warm background practical, cooler face; or the reverse).
5. **Protect skin.** Strong green, magenta or saturated hues on faces look sick. Use that only
   when the story wants unease; otherwise keep the key near natural and push colour into
   backgrounds, edges and practicals.
6. **Commit on set, light to the LUT.** Decide the look in prep, monitor through it, and light
   so the image already looks like the grade.

## Kelvin reference

| Source | Approx. Kelvin | Notes |
|---|---|---|
| Candle, fire | 1,500–2,300 | Flicker matters as much as colour |
| Sodium vapour street light | ~2,000, very orange | Narrow spectrum; read as "city night" |
| Household bulbs | 2,700–3,200 | Many warm LED bulbs ~2,700 |
| Tungsten film light | 3,200 | |
| Sunrise/sunset sun | ~3,000–3,600 | Sky away from the sun stays blue and darker |
| Midday sun | ~5,400–5,800 | Measured 5,400 (winter afternoon) to 5,760 in Rob Ellis's tests |
| Daylight film light | 5,600 | |
| Overcast | ~6,500 | |
| Open shade / blue sky | 8,000–10,000+ | Rob Ellis measured ~9,800–10,000 in clear shade; near a brown fence it read ~5,400 |
| Moonlight (physical) | ~4,000–5,600+ | Reflected sunlight; looks blue to the eye because of night vision |

Camera direction is inverted: a **lower** camera Kelvin cools the picture, a **higher** one
warms it. If lights and camera match, white is white whatever the number.

## Choosing white balance

- **Neutral base, then shift:** match the lights to each other, then move the camera Kelvin
  for mood. Rob Ellis: a 3,200 K practical plus a 3,200 K key balanced at 3,200 looks neutral;
  raising the camera to warm it keeps lamp and key consistent with each other.
- **Time of day:** morning sun at ~3,600 K on the lights with the camera at ~4,600 K reads
  "just after sunrise"; matching camera to lights would make it look like midday.
- **Split balance for contrast:** set the camera between your warm and cool sources so both
  read as colours. Example (Rob Ellis): lamps and bounce at 3,200, window at 10,000 plus a
  full CTB, camera at ~5,500. The warm side goes rich, the cool side stays cold.
- **Wandering DP's night base:** camera ~3,900 K, moonlight ~4,300 K, practicals ~2,900 K.
  Warm reads a little warmer than warm, the outside reads cool but not saturated blue, and
  he makes the outside greyer still in the grade.

## Gels and digital equivalents

| Gel | What it does | Typical use |
|---|---|---|
| Full CTO | ~5,600 K → ~3,200 K | Daylight unit as tungsten/lamp light |
| 1/2, 1/4 CTO | Smaller warm shifts | Warming bounce, late sun, flattering skin |
| CTS (straw) | Yellower warm | 1/4 CTS for a morning glow; 1/2 CTO + straw on tungsten for golden hour |
| Full CTB | ~3,200 K → ~5,600 K | Tungsten unit as daylight; costs a lot of output on tungsten, so prefer daylight units |
| CTB on a daylight unit | Colder than daylight | Cold evening sky, stylised moon |
| Plus green / minus green | Adds green / adds magenta | Match fluorescents or LEDs with a tint; correct a green-spiking source |
| Sodium vapour, fluorescent green | Street and institutional colours | Night exteriors, grim interiors |
| Steel blue, pale navy, cyan | Stylised moon | Saturated night looks |
| ND gel | Cuts level, no colour change | Windows, practicals |

Most RGB/bi-colour LEDs now have gel presets (CTO, CTB, plus/minus green, sodium, CTS).
Faster than gels, but check on camera: the same preset looks different across brands.

## Warm/cool contrast for depth

- Place the contrast in planes: warm practical in the background, cooler key on the face
  (or a cool window behind and a warm face). Different colour plus different distance sells
  depth.
- Common pairs: warm/cool, orange/green, red/cyan, pink-purple/tungsten yellow.
- You don't have to use exact complements. Strong green on skin looks bad, so shift a
  green to teal for the key and keep pure green on edges or walls. A third, small accent
  colour (a dim tungsten edge, candles) stops a two-colour palette feeling monotonous.
- Push the cool side further than you think: a 10,000 K unit can still read neutral if the
  camera is warm-balanced; add CTB to make it read cold.
- Seamus McGarvey's caution and opportunity: colour works unconsciously. Pick a palette that
  means something for the story (a recurring red for unease, a colour per character) rather
  than decoration.

## Mixed daylight and tungsten interiors (day)

Options, cheapest first:

1. **Go all daylight.** Key through the window at ~5,600 K; turn off practicals or let them
   be small warm accents. Simplest and most natural.
2. **Embrace the mix.** Daylight ambience, a tungsten practical as a warm accent. Aputure's
   elevator example: full CTO plus half plus green on the "bulb" side, CTB on already-daylight
   units outside to push the two sides apart, haze to soften.
3. **Gel the windows** (CTO or ND rolls) when you must balance to tungsten. Effective but
   slow and expensive on big windows.

To make artificial daylight believable (Rob Ellis's measured approach):
- Hard sun at ~5,600–5,800 K from a high, steep angle.
- Sky bounce above the window, cooler than the sun. His meter showed the real sky
  contribution at the window was ~6,800 K, much warmer than the 10,000 K shade reading,
  because the garden and walls reflect warmth.
- Ground bounce in its own colour (wooden decking ~3,400 K, garden ~4,700 K).
- If sun and fill are the same temperature, the scene reads as sunrise/sunset, not midday.
- Sunset room: sun 3,200 K, sky/outdoor bounce 3,200 K, interior bounce a little cooler
  (~4,200 K) so the image isn't one flat orange.
- Mood shift without moving lamps: cool only the ambient bounce (he pushed it to ~20,000 K)
  and the same room turns melancholy.
- Temperature as in heat (Aputure's "faking temperature"): a hot day is a warm 2,700 K bounce,
  hard blown-out sun through the window and a fog filter; a cold day is soft light only, no
  direct sun, camera at 3,200 K and a 6,500 K unit plus blue gel bounced overhead.

## Night, moonlight and street light

Physically moonlight is reflected sunlight, roughly daylight in colour; it looks blue because
in the dark our eyes lose colour sensitivity and favour blue. Blue night in film also comes
from the day-for-night tradition (Matt Workman). So blue is a convention, and a choice:

| Look | Recipe | Feels |
|---|---|---|
| Deep blue | Daylight unit + full CTB or steel blue, camera ~4,000 K | Sad, mysterious; easy to overdo |
| Silver | ~6,000 K unit + 1/4 plus green | Bright, romantic, slightly unreal |
| Natural | 5,500 K soft source through the window, camera slightly lower | Quiet, closest to real |
| Grey-blue | Tungsten + full CTB, camera at 3,200 K | Hard, cool but not saturated |

- Moonlight is a hard source (small and far away) even though it is reflected.
- City night interiors are usually lit by street light from below, not moon from above.
  Up-light reads "street lamp", so make it sodium orange, not blue (Wandering DP).
- Desaturate night slightly; the eye sees less colour in the dark.
- Warm practicals (~2,000 K bulbs, candles) against a cool moon window are the classic
  saturated night palette. Aputure's example: practicals at ~2,000 K, moon through the window
  from a fresnel at 6,500 K plus pale navy gel.

## Matching LEDs and practicals

- Find out the real colour: swap bulbs to known Kelvin or use smart/RGB bulbs; read with a
  colour meter if you have one; judge on camera, not by eye.
- Match the key to the practical that motivates it, then move the camera balance.
- Practicals too bright: swap to dimmer bulbs, put ND or diffusion inside the shade, dim.
  That also lets you open the iris for a softer background.
- Watch tint (green/magenta), not just Kelvin, especially when mixing brands of LED, cheap
  strips and existing fluorescents. Correct with plus/minus green or the fixture's tint
  control.
- Scout at night for night work. Wandering DP's lesson from a tungsten-and-gel night
  exterior: shop lights he couldn't switch off or colour made the colour unfixable. List every
  source in frame, and arrange in advance to turn off, dim or gel each one.

## RGB used tastefully

- **Motivate it:** a red digital clock (gridded red key close in, faint blue fill off the
  ceiling); fairy lights in a window (red backlight plus blue key mixing to purple on skin);
  candle or fire (soft bounce with the fixture's flicker effect); a faulty bulb (murky green
  with an irregular flicker).
- **Use off-colour on purpose:** a constant off-screen red in an otherwise neutral kitchen
  (The Bear) or garish pink and green on skin (Uncut Gems) adds tension because it feels
  wrong. Do it when the story is about unease.
- **Emotional realism:** exaggerate colour toward what the character feels. The same
  bathroom: soft 5,600 K top light plus 1/4 CTS window for a hopeful morning; hard
  fluorescent-green top light plus 2,700 K window, darker, for a low moment.
- **Avoid the cliché:** one colour on the wall, another on the subject is the YouTube look.
  It works because of plane separation; the same idea is subtler with closer hues and a
  natural skin key.

## Colour quality: CRI, TLCI, spectrum

- **CRI** compares a small set of test colours to a reference source, for the human eye.
  Check **R9** (saturated red); it predicts skin tone rendering best.
- **TLCI** uses 24 colour-chart patches and models a typical camera, so it catches narrow
  spectral gaps better.
- Both are averages. A light can score well and still have a spike that turns skin magenta
  or green on a particular camera.
- Aim for 95+ on both; never accept below 90 for faces. A colour fault across a whole day is
  expensive or impossible to fix in post.
- Test unfamiliar fixtures on the actual camera with a face and a colour chart before the
  shoot, especially when mixing brands.

## Consistency through to the grade

1. **Build the look in prep.** Ben Davis: a simple show LUT, basically a film-like print
   emulation with normal skin and a good colour range, made with the colourist. Nothing
   extreme.
2. **Monitor through it.** All monitors show the LUT. If a scene should be cold, light and
   balance it cold; if moody, expose it moody. Don't count on the grade to create the look.
   Geoff Boyle lights partly off the LUT'd monitor for this reason: it shows what will go
   black and which highlight must be held for the final display.
3. **On-set adjustments:** with a DIT, CDLs (lift/gamma/gain and tint per shot) can carry
   near-final colour into dailies; without one, give the same LUT to the editor so the cut
   doesn't drift.
4. **Write the colour rules:** camera Kelvin, key Kelvin, ambient Kelvin, practical Kelvin,
   tint, gels. Repeat them for every setup, pick-up and AI shot prompt.
5. **Match cameras:** use one camera model where possible; otherwise convert each source to
   a common colour space (a colour space transform in Resolve) before grading.
6. **Brief the colourist** with one clear reference and a short look description, then let
   them work.
7. **Know who grades.** Wandering DP points out that on commercials EI and white balance are
   often changed in post anyway. That is a reason to make the on-set image clear and
   finished-looking, not a reason to stop caring.

## Step by step: warm/cool night interior

```
         WINDOW (moon: 5,600-6,500 K + CTB or pale navy, hard, from outside)
   ==========|||||====================
               \\\  slash on back wall
   [practical lamp 2,000-2,700 K, dimmed]
                    TALENT ---> looks toward lamp side
   KEY: soft, gridded, 2,700 K, upstage,
   motivated by the lamp
                                   CAM (on the dark side of the face)
   neg/black on camera side; dim warm bounce from an open doorway behind camera
```

1. Choose camera balance: ~3,900–4,300 K for warm-but-not-orange practicals and a cool,
   not cartoon-blue, window.
2. Set the practical (bulb swap, dimmer) so the shade glows but doesn't flare the frame.
3. Key from the lamp side, upstage, same Kelvin as the practical.
4. Moon through the window as a hard slash on the back wall and a cool edge on the talent.
5. Add a tiny warm accent in depth (doorway, second lamp) so the dark has a highlight.
6. Haze lightly if the moon shaft should be visible. Lock the colour rules.

## Common mistakes

- Auto white balance or changing Kelvin between setups of one scene.
- A daylight unit keying a scene "lit" by a visible tungsten lamp (or the reverse) with no
  reason for the mismatch.
- Sun and sky at the same temperature for a midday look.
- Saturated blue moonlight on faces; skin in pure green.
- Ignoring tint on mixed LEDs; low-CRI/TLCI units on faces.
- Two-colour RGB looks with no motivation.
- Gels chosen by eye on set without checking the camera picture.
- No scout at night, so uncontrolled street or shop lights ruin the palette.
- Shooting log and slapping a downloaded LUT on afterwards instead of lighting to it.

## Sources

- Improve Your Lighting Using Colour Temperature - Lighting with Colour Part 1 (Rob Ellis) — https://www.youtube.com/watch?v=AlVWC_qycVw
- How to Turn Day into Night with White Balance - Lighting with Colour Part 2 (Rob Ellis) — https://www.youtube.com/watch?v=AjihUqLstG4
- Lighting with Mixed Colour Temperatures - Lighting with Colour Part 4 (Rob Ellis) — https://www.youtube.com/watch?v=WJVR5KhM0Vw
- How to Use RGB Lighting - Lighting with Colour Part 5 (Rob Ellis) — https://www.youtube.com/watch?v=kL7qdqtBFtc
- Mastering Color Temperature in 3 Steps (Rob Ellis) — https://www.youtube.com/watch?v=TwEBxvlflUo
- The Trick to Creating Realistic Daylight on Camera (Rob Ellis) — https://www.youtube.com/watch?v=H3hUtvjTCQo
- How To Match Different Cameras - Colour Space Transform in Resolve (Rob Ellis) — https://www.youtube.com/watch?v=4ZWmtZnsQP4
- Why I Overlit This Night Scene (Wandering DP) — https://www.youtube.com/watch?v=TT13uumcUxk
- Cinematography Trick - The Night Light (Wandering DP) — https://www.youtube.com/watch?v=9iBLoCbZCV8
- You Asked, I Answer: Tint or Tent? (Wandering DP) — https://www.youtube.com/watch?v=32srkBUgHMc
- You Asked, I Answer: Camera Settings PSA (Wandering DP) — https://www.youtube.com/watch?v=Pnjz9Mh0GGo
- Vibe Coding in Game Dev and Moonlight Controversy (Cinematography Database) — https://www.youtube.com/watch?v=LWNOQikrjUk
- 5 Reasons To Light Films With Colour (In Depth Cine) — https://www.youtube.com/watch?v=kOj5nRJZX4M
- How LUTs Can Elevate Your Cinematography (In Depth Cine) — https://www.youtube.com/watch?v=4w3I4uRibOA
- Q&A: How Do Cinematographers Work With Colourists? (Re-Upload) (In Depth Cine) — https://www.youtube.com/watch?v=fCEeA090kzw
- Working with LUTs || Ben Davis (Cooke Optics) — https://www.youtube.com/watch?v=MKJjMQUHYT0
- Using colour in cinematography || Seamus McGarvey || Masterclass (Cooke Optics) — https://www.youtube.com/watch?v=Sk5sX7EezcQ
- Digital Sensors and Dynamic Range (Part 1) || Spotlight || Geoff Boyle (Cooke Optics) — https://www.youtube.com/watch?v=iPHDpy9PcLA
- How to Know if Your Film Light is ANY Good | CRI Vs. TLCI Explained (Aputure) — https://www.youtube.com/watch?v=c9Dj5WwX_WY
- LUTS: And How Filmmakers Use Them (Aputure) — https://www.youtube.com/watch?v=6wU-3JMGljA
- How to Use Color Gels Creatively [8 Easy Setups!] (Aputure) — https://www.youtube.com/watch?v=GZ1lmTirRN0
- Cinematic Lighting: Faking Temperature (Aputure) — https://www.youtube.com/watch?v=7xlCVbmaXuQ
- How to Light a Night Scene | 4 Cinematic Tips for Moonlight (Aputure) — https://www.youtube.com/watch?v=hosNTseoBk4
- Color Contrast Lighting | Advanced Cinematography Techniques (Aputure) — https://www.youtube.com/watch?v=DXEt48AEvdI
- The Blue & Orange Look | How to Balance Color Tones (Aputure) — https://www.youtube.com/watch?v=D-vlhJECUWM
