# Night Interior: Practicals, Motivated Light and Pools of Darkness

Night interiors are where the method in SKILL.md is easiest to see: almost everything is
dark, so every source has to be chosen, motivated and placed on the far side of the face.
The practical in frame is usually the *story* of the light; a film light hidden nearby
does the actual work.

## Core principles

1. **Classify the scene first, then place the lamp.** Once you know the scene type and the
   dark side of the line, ask art department to put the practical on the far side of the
   talent. The order you want, seen from above, is light, talent, camera. The order you
   never want is light, camera, talent (the lamp beside the lens front-lights everything
   flat). Moving a table lamp to the other side of the actor is often the single biggest
   improvement on a weak night set.
2. **The practical glows; a film light keys.** A bulb exposed so the shade looks right is
   almost never bright enough to expose the face. Dim the practical until it reads as a
   glow, then add an off-camera unit that copies its **direction, colour and quality**
   (soft source with a grid for a shaded lamp, harder for a bare bulb). Flag it off the
   lamp, the wall and the talent's arms so nothing shows the trick.
3. **Darkness is a ratio, not underexposure.** Rob Ellis's test: a key at T2.8 with fill
   at T1 (8:1) reads as "a man in a dark room at night" even though the face is properly
   exposed. Drama at night usually lives at 4:1 to 8:1 and beyond. Get the feeling from
   contrast between areas, not from a muddy overall level.
4. **Lower your ISO in the dark.** Counter-intuitive, but both Wandering DP and Rob Ellis
   recommend it: shooting at the low end of the camera (e.g. 400 instead of 1600, or 100
   instead of 400 on a Pocket 6K, which Blackmagic rates at about 9.5 stops below middle
   grey versus 7.5) forces you to put more light on the sensor. Shadows sit above the
   noise floor, the histogram gets a "fat toe", and you darken in the grade. Only do it
   when nothing important is clipping; practical bulbs may clip and that is fine.
5. **Depth comes from pools, not from a wash.** Break the frame into light, dark, light,
   dark ("salt and pepper"). A huge flat area of black looks like a cover-up; one small
   highlight in the background makes the blacks feel darker. Pull talent off the wall so
   there is room for a pool or a practical behind them.
6. **Warm against cool.** The classic night interior is warm tungsten practicals against
   a cool "moon" or street ambience through the windows. Even with low values this colour
   separation gives depth.
7. **Show the source once, then take liberties.** Bradford Young's approach: once the
   audience has seen where the lamp is, you can go round the actor 360 degrees and accept
   that the reverse is a silhouette with an edge. Coverage becomes turning lamps off and
   on, not relighting.

## Exposure targets (starting points)

| Element | Where to put it |
|---|---|
| Face (key side) | Normal skin exposure or up to 1 stop under; dark-side key |
| Face (shadow side) | 2 to 3+ stops under key (4:1 to 8:1+); negative fill on the camera side |
| Lampshade | Just hot enough to glow, roughly 1 to 2 stops over key, texture still visible |
| Bare bulb used as "context" | Can clip; Rob Ellis ran a background bulb at 100% so the key reads as coming from a lamp like it |
| Background walls | Around fill level or below; add one pool or practical so it isn't flat |
| Window (night) | Cool, low; 1 to 2 stops under key unless it is a story source |

## Preparing practicals

| Problem | Fix |
|---|---|
| Bulb too bright or burns out in frame | Put it on a dimmer (household bulbs of 60 to 150 W are easy to control); dulling spray or a dot of ND on the centre of the bulb; ND gel inside the shade |
| Dimming tungsten turns it orange | Expected and often useful. If you need warmth *and* output, run two bulbs at around 60% rather than one at full (Julian White) |
| Period bulb too weak | Hide a small LED behind it and bring it up only when the bulb is not in shot, roughly doubling output without changing what the lens sees |
| Shade burns out | Line the side facing camera; cut an opening in the back of the shade so light spills toward the actor while the visible side stays dim; diffusion over the top of the shade |
| Lamp throws a hot ring on the wall | Black-wrap hood inside the shade, or a small cutter |
| Colour mismatch with your LEDs | Swap in an RGB/bi-colour E27 bulb controlled from an app; set it to about 2700 K and dim it, or match it to your key and white-balance warm |
| Household LED strobes or can't dim | Replace it. Use film-grade bulbs you can control from the cart |

**Bradford Young's lamp key:** take a lamp of the same kind as the one in shot, with a
matching (art-directed) shade, put it on a stand, build a three-sided foamcore box around
it with the open side toward the actor, add diffusion if needed and walk it in. Same
filament, same colour, same energy, almost no footprint.

## Setup A: two people, one table lamp (office scene)

```
            [neg / dark wall]
   CAM B                         
    \        A ----> <---- B        A and B face each other
     \      (key side)             eyeline across the room
      \       ^
   [LAMP] [LED+grid, CTO'd, ~3200 K]   <- off-camera key, same side as lamp
                \
                 CAM A  (dark side: sees A's shadow side)
```

1. Choose the dark side for each single; put the visible lamp on the far side of the
   person you are covering first (Aputure's one-lamp lesson put it beside the more
   threatening character for extra contrast).
2. Expose the lamp first so it looks right in frame.
3. Key each actor with a soft unit above and just beyond the lamp, cross-keying so both
   faces read as lit by it. Grid it and black-wrap anything that hits the walls.
4. Negative fill on the camera side; a dark wall does this for free.
5. Add one background accent (a second dim practical or a cool slash through a window)
   so the frame isn't one flat dark mass.
6. Colour: either 3200 K lights with the camera at 5600 K for a strong amber, or match
   everything to the key and pull warm in the grade. Decide once and hold it.

## Setup B: moonlight through the window, seen from inside

1. Light **from outside**: a daylight LED bounced into a 12x12 UltraBounce, or pushed
   through an opal frost or a frosted window, gives a soft moon wash. Bounced reads more
   natural than direct; Valentina V found a direct panel looked fake and bounced it off a
   wall instead.
2. Use colour mainly through white balance: daylight units with the camera at 3200 to
   4300 K go blue; tungsten practicals at the same setting stay warm. One balance, two
   colours.
3. Extend the moon where the window can't reach (under a table, a far corner) with a
   small unit set to exactly the same colour, so the ambience feels like one source.
4. Shears and curtains are your controls. Leave part of the window clear so light carries
   into the room while the shear in shot does not blow out.
5. **City alternative (Wandering DP's "night light" trick):** when you can't afford a
   moonlight rig, sell the window as street light: up-light from below the window,
   sodium-vapour orange rather than blue, with shears to break it up. Upward, warm and
   textured reads instantly as "apartment in a city at night".

## Setup C: TV, monitor, phone and fridge light

| Source | How |
|---|---|
| TV | A panel just out of frame, cool or blue against warm room colour; use the fixture's TV/flicker effect, or a person riding a dimmer irregularly. Often it doubles as the key |
| Computer monitors | Don't rely on real screens (flicker, rolling bands, no control). Tape a small RGB panel low on the monitor, out of the reflection in glass, and fade it up on cue |
| Phone | Can be the real source in a close-up; add a tiny soft unit from the same angle if the face needs more |
| Fridge | Tape over the fridge's own bulbs (white tape where seen, black where not), put a small RGB panel inside at 3200 K or warmer, and open the door for the light, not just the prop |

## Setup D: lighting gag (lights switch on)

Do the gag on the shot that needs the fewest units, often an insert or close-up. Rig an
overhead lantern matched to the practical (CTO'd), group it with the practical on one
dimmer/app channel and switch both together. In a wide you would need five or six units to
fire in sync.

## Setup E: candles and firelight

- Test candles. Beeswax or beeswax-blend burns clean with a solid flame; cheap thin wicks
  give a tiny, nervous flame. Double or triple wicks give much more light but more smoke.
- Supplement with more candles, not film lights: Gavin Finney's gaffer built a metal tray
  of 20 to 30 pillar candles on a wheeled stand, so the fill flickers in sync with the
  candles in shot when someone walks past.
- Real flame doesn't flicker unless air moves; avoid constant artificial flicker.
- Check the eyes: only flames should be in the catchlights.
- Continuity: candles burn at different rates; someone must trim, swap and relight between
  takes.

## Room tone without flattening

- An overhead soft panel above the action, barely on, leaks a base level where you need
  it without a new direction.
- A very large source behind camera (e.g. bounce into a 12x20) at a tiny level raises the
  shadow floor without reading as a second key.
- A small spot bounced into the ceiling or wall above the scene raises ambient locally.
  Wandering DP keeps such a rig ready on every location.
- Catchlights matter at night: a small low-level eye light by the lens makes a character
  direct; no catchlight makes them blank or threatening (Rob Ellis).

## Common mistakes

- Lamp on the camera side: flat, fronty, no depth.
- Exposing the face with the practical, so the shade is a white blob.
- Underexposing and lifting in post, so the noise ends up in the shadows.
- One giant black area with nothing in it; actor pressed against a wall.
- Key too hot on a tiny, close source: hot spot plus a cliff of falloff.
- Colour that doesn't match the practical it is meant to come from.
- People "sleeping" in a beam of light. Julian White's rule: light the room behind them and
  let them read as a silhouette.
- Real monitors and household LEDs left in shot: flicker and banding.

## Sources

- Cinematography Trick - The Night Light (Wandering DP) — https://www.youtube.com/watch?v=9iBLoCbZCV8
- Lower Your ISO in the Dark (Yes, Really) (Wandering DP) — https://www.youtube.com/watch?v=EqrlTiZPRgU
- Feature Film Breakdown: Dark - One Light (Wandering DP) — https://www.youtube.com/watch?v=L2RnrFHaua0
- Cinematography Series #002: The Right Amount of Darkness (Wandering DP) — https://www.youtube.com/watch?v=sguP2JNdOlA
- You Asked, I Answer: Haze Issues (Wandering DP) — https://www.youtube.com/watch?v=E6Ib-XV7egI
- How to Light and Expose for Darkness (Rob Ellis) — https://www.youtube.com/watch?v=AVGx-LCvSFE
- Where to Light for Emotion (in the dark) (Rob Ellis) — https://www.youtube.com/watch?v=bCKFlLsxdrw
- RGB Bulbs for Filmmaking - Not Just a Cool Gadget (Rob Ellis) — https://www.youtube.com/watch?v=qNseRVDbSNE
- Lighting Practical Sources in Film || Bradford Young (Cooke Optics) — https://www.youtube.com/watch?v=npawRSk5tiw
- Cinematography Lighting Tips: Practicals and Night Scenes || Julian White (Cooke Optics) — https://www.youtube.com/watch?v=nJcWcXN25CY
- Working with Candlelight || Gavin Finney (Cooke Optics) — https://www.youtube.com/watch?v=zOZ2rtxMDGo
- Shooting with Practicals | Motivating Light (Aputure) — https://www.youtube.com/watch?v=FYJeBMwOtz0
- Lighting a Scene With One Lamp (Aputure) — https://www.youtube.com/watch?v=Sx3wAbeHLKk
- Cinematic Lighting 101 | How to Use Practical Lights! (Aputure) — https://www.youtube.com/watch?v=4tkW1iI1wDE
- Indie Filmmaking: Creating Moonlight (Aputure) — https://www.youtube.com/watch?v=h4eBrvElYEI
- How to Light for Darkness | 5 Cinematography Techniques (Aputure) — https://www.youtube.com/watch?v=rNggiaosjuw
- Shooting Night Scenes During the Day?! | Essential Tips for Shooting Moonlight (Aputure) — https://www.youtube.com/watch?v=ulGSTxurnUM
- JOKER | Hollywood Lighting Techniques (Aputure) — https://www.youtube.com/watch?v=2dPbi8ydokI
- Our Guide to Comparing Lens Diffusion Filters (Aputure) — https://www.youtube.com/watch?v=lZzJKgjLEIE
