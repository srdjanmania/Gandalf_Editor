# Shooting motion picture film (Kodak reference guide, distilled)

Distilled in our own words from the Kodak essential reference guide for filmmakers (VISION2/early
VISION3 era, so stock names and workflows are dated): stock and EI, exposure and latitude, filter
and ND maths, gray card for the lab, push/pull/bleach bypass, storage and shipping, formats.
For a digital show the look-related parts (latitude behaviour, filter maths, aspect ratios) carry over.

Source: pdftxt/kodak-essential-reference-guide-for-filmmakers.txt (Kodak, c. 2007-2008 edition; VISION2/early VISION3 era, ECN-2, telecine/DI workflow). Paraphrased and compressed; tables are summarised, not reproduced. Where the OCR of a table is garbled, this is flagged. Page numbers are the printed page numbers of the guide.

Scope note: the guide is a general reference. It does NOT contain per-stock data sheets (no latitude, grain or filter-factor figures for individual stocks, no 5219/5213 sheets). Its numbers are generic, and many are stated "approximately". Always test.

---

## 1. Choosing the stock: daylight vs tungsten, speed, look

**Situation: you have to pick a stock for a given light source and light level.**
- Camera films come balanced for 3200K tungsten (T) or 5500K daylight (D). Daylight film has roughly equal red, green and blue sensitivity (daylight's spectrum is flat); tungsten film has extra blue sensitivity and less red to compensate for tungsten's red-heavy output (p.25-26, 58).
- Kodak's own selection table (p.45) gives, per stock, a suggested filter and ND for daylight, and a suitability grade (A best, B good, C possible, D difficult, NR not recommended) for four situations: daylight exterior, interior with window light, well-lit studio, limited light. Compressed (the OCR of the grade columns is partly scrambled, so treat the grades as indicative):
  - EI 50 D: no filter, ND none to 0.6 outdoors. Best in daylight exteriors, poor for low light.
  - EI 100 T: 85 outdoors, ND 0.3-0.6. Good in studio; difficult for window-light interiors.
  - EI 200 T: 85, ND 0.6-0.9. Studio good; usable in limited light.
  - EI 250 D: no filter, ND 0.9 in sun. Best choice for daylight and window-light interiors; with an 80A it can be used under tungsten.
  - EI 500 T: 85 (or 81EF in weaker daylight), ND 0.9. Best for limited light and studio.
- Reasoning Kodak gives: slow stock = tighter grain, less texture; fast stock = more texture, which you can choose deliberately even in daylight. Low-contrast stocks see more into the shadows and are softer and less saturated, which helps when the negative will be scanned/transferred and you want maximum tone scale. Using different stocks is a way to separate looks within one film (p.45).
- Five questions to ask before choosing (p.45-46): where it ends up (film or digital), daylight or tungsten, unpredictable/low light, need for finer image structure, colour saturation, blue-screen work, softer/lower contrast.
- Negative vs reversal: negative has wide latitude, fine grain, widely available processing, but needs printing or scanning. Reversal gives a direct positive with brilliant saturation but very narrow latitude (p.46). Use negative unless you specifically want the reversal look.
- The "film look": Kodak quotes a cinematographer saying film look is exposure latitude, not grain (p.61).

## 2. Exposure Index (EI), speed, and rating the stock

- EI is the speed value for use with a meter. It comes from a "speed point" on the characteristic curve (0.1 density above base plus fog) and is calibrated by practical picture tests with allowance for normal equipment variation (p.50, 52).
- Standard speed numbers are 1/3 stop apart (32, 40, 50, 64, 80, 100, 125, 160, 200, 250, 320, 400, 500, 650, 800); one stop = double/half (100 vs 200) (p.52-53).
- The guide says EI is typically about one stop lower than the ASA/ISO figure used for still films ("EI 500 is equivalent to ASA/ISO 1000") (p.47). Caveat: this is the guide's own statement; for the 500T stocks of the era the labelled speed is simply 500 EI, so treat the claim as "motion picture ratings are conservative", not as a conversion formula.
- Speed vs. grain: the fastest, largest grains are the ones that record shadows, so graininess is most visible in shadows and underexposed areas (p.55).
- Exposure formula (p.109-111): exposure depends on shutter time, EI, light intensity, and aperture. At 24 fps with a 180 degree shutter, exposure time is 1/48 s. Worked examples: EI 100, 100 fc, f/2.8 equals EI 200, 50 fc, f/2.8 (doubling EI halves the light needed); EI 100, 100 fc, f/2.8 equals EI 100, 200 fc, f/4 (closing one stop needs double the light); 48 fps with EI 400 at 100 fc is f/4 (doubling the frame rate halves exposure time = one stop, so you need more light or more speed).
- Radiation/age sensitivity increases with speed: a 500-speed stock shows about three times the radiation-induced change of a 125 stock (p.105). Slow stock is safer for travel (see section 9).

## 3. Exposure and latitude: how far can you push your exposure choices

**Situation: deciding how to expose a negative and how much error you can afford.**
- Kodak's general figure (p.111): colour negative latitude is about 10 to 12 stops total. A face more than 5-6 stops darker than normal should simply be black; a face 5 stops brighter than normal should be white. That is a statement of scene range around a normally exposed face, not a licence to be careless.
- Conservative advice: "err on the side of over-exposure" to get a "bullet-proof" negative; too much information on the negative is better than too little (p.111).
- Worked latitude example (p.53-54): a scene brightness range of 60:1 = 1.8 log E. On a curve spanning about 3.0 log E, that range can be shifted in steps of 0.3 log E (one stop) two steps left or right before running off the curve. So in the example the underexposure latitude is two stops and the overexposure latitude is two stops, i.e. the usable latitude shrinks as the scene range grows. Practical reading: the more contrasty your lighting (bigger scene range), the less error you can absorb.
- Where tones fall on the curve: shadows on the toe, midtones on the straight line, highlights on the shoulder. Shadow detail is the toe, highlight detail the shoulder (p.49-50). On a negative, shadows are the clear/thin areas and highlights the dense areas.
- Consistency matters more than any single choice: consistent exposure minimises dependence on the lab, because every lab correction costs something in image quality (p.112).

**What intentional exposure changes do (p.112), once corrected back to a normal image:**

| Overexposed (then corrected) | Underexposed (then corrected) |
|---|---|
| less apparent grain | more apparent grain |
| more saturated colour | less saturated colour |
| richer blacks | smoky blacks |
| increased contrast | lower contrast |
| | less perceived sharpness |

(Kodak notes Ansel Adams preferred "increased/decreased exposure" for intentional changes, "under/over-exposure" for errors.)

- Under- and over-exposure also lower resolution: resolving power peaks at intermediate exposure and falls off at high and low exposure (p.56-57).
- Reciprocity: at very long or very short exposure times (the law is reliable for roughly 1/5 s to 1/1000 s for B/W film) colour film loses speed, shifts colour balance, and changes contrast. Speed and colour shifts can be compensated; contrast change cannot (p.53). Practical consequence: very low light with long exposures (time lapse, slow frame rates) needs a test, not a formula.

## 4. Metering

**Incident meter (p.115-116)**
- Reads light falling on the subject. Hold in the subject lighting, enter EI and shutter/frame rate, read the T-stop. Very reliable and easy.
- Manufacturers say point the dome at the camera; "some notable cinematographers" always point it at the key light instead, claiming better shot-to-shot consistency.

**Spot (reflected) meter**
- Whatever you point at is rendered as middle gray (18% reflectance), whether it is or not. Examples from the guide: snow 5 stops above middle gray metered directly gives an exposure 5 stops under, so the snow looks gray; a black shirt 3 stops below middle gray gives 3 stops over, so it looks gray. Know what you are measuring and add or subtract accordingly.
- Take readings from the camera axis.

**Meter set-up and checks**
- Enter the correct EI and frame rate; most cine meters assume a 180 degree shutter. For any other angle compensate: a 90 degree shutter needs one stop, so a film with EI 250 is entered as 125 (p.116). Compensate also for filters on the lens.
- Have meters checked for accuracy over the whole scale (uniform error is tolerable; inconsistent response between high and low levels is not). Check spot meters for aim accuracy (read a small distant bright source) and flare (read a small dark patch from far and from near; a lower close reading means flare; use a cardboard tube) (p.116).
- Photocell response differs from film response: a strongly coloured scene can fool the meter into mis-exposing (p.115).

**Reference values**
- ANSI standard average scene reflectance is 16%; Kodak studio practice uses 18% gray, one-sixth stop different, which is insignificant with today's latitude (p.117).
- Stops vs ratios: 2:1 = 1 stop, 4:1 = 2 stops, 8:1 = 3 stops, 16:1 = 4 stops of difference between key side and fill side (p.135). The fill is always the "1". Night scenes: fill at least 2 stops under key (p.134-135). Lighting continuity can be expressed as a ratio per sequence.
- Lens stops: T-stops account for light loss in glass, f-stops do not; meters compute f-stops, you then set the lens by T-stop (p.66, 110). Scrims: a single scrim cuts about half a stop, a double scrim about one stop (p.137).

## 5. Kodak Gray Card Plus: the on-set reference for the lab

This is the most film-specific practice in the guide (p.117-120). The card tells the lab/colorist what you intended.
- Shoot it at the head of each roll and at every major lighting change.
- Place it in the subject lighting, same intensity and colour, filling at least about 15% of frame; tilt to avoid shadows and flare. Determine normal exposure with your incident meter, spot-meter the gray from the camera position, adjust card or light until it agrees with the T-stop you chose; shoot it with some of the scene in frame if possible.
- If the scene is cross-lit or mainly backlit, light the card separately (C-stand or held near camera) with a source of the same colour temperature as the scene.
- Mixed colour temperatures: either read the temperatures, take the visually dominant area and shoot the card there; or work out an average temperature and light the card to that using a separate unit (dimmer or gels). When the card is graded to neutral, the following scene is corrected warmer or cooler accordingly.
- Deliberately non-neutral light (fluorescent, household tungsten without correction): light the card separately in the same dominant colour balance; grading the card to neutral then corrects the scene toward natural.
- To signal a lighter or darker grade (for example day-for-night shot at normal exposure, to be darkened later): shoot the scene normally but over-expose the card to darken, under-expose the card to lighten. The amount is the grading reference.
- To preserve deliberately coloured lighting, shoot the card under white (film-balanced) light, otherwise grading the card to neutral will strip your creative colour.

## 6. Colour temperature and filters

### 6.1 Colour temperatures worth remembering (p.26-27)
- Candle flame about 1850K; 40 W bulb 2650K; 75 W 2820K; 100 W 2900K; 3200K tungsten studio lamp 3200K; photoflood 3400K; daylight-blue photoflood 4800K; xenon 6420K.
- Daylight: sunrise/sunset about 2000K; one hour after sunrise 3500K; early morning and late afternoon about 4300K; summer noon (Washington DC) about 5400K; direct midsummer sun 5800K; overcast sky 6000K; average summer sun plus skylight 6500K; light shade 7100K; average shade 8000K; summer skylight 9500-30000K.
- Sunlight is not daylight: daylight is sunlight plus skylight.

### 6.2 The two conversion filters (the ones you will actually use)

| Situation | Filter | Exposure loss | Conversion |
|---|---|---|---|
| Tungsten-balanced film in daylight | 85 | 2/3 stop | 5500K to about 3400K |
| Daylight-balanced film under tungsten | 80A | 2 stops (factor 4) | 3200K to 5500K |

- Kodak states the same asymmetry in the film chapter: shooting tungsten film in daylight with an 85 costs only 2/3 stop, but shooting daylight film under tungsten costs 2 stops (p.47). That is why tungsten stock plus 85 is the usual all-round choice and why on 500T an "EI 320 with 85" is what you meter at outdoors.
- Film can labels carry both ratings (a "tungsten rating with 80A" and a "daylight rating with no filter", p.98). Check which line applies before setting EI.
- Full conversion family (p.124): 80A 2 stops (3200 to 5500K); 80B 1 2/3 stops (3400 to 5500K); 80C 1 stop (3800 to 5500K); 80D 1/3 stop (4200 to 5500K); 85C 1/3 stop (5500 to 3800K); 85 2/3 stop (5500 to 3400K); 85B 2/3 stop (5500 to 3200K); 85N3 1 2/3, 85N6 2 2/3, 85N9 3 2/3 stops (85 combined with 0.3, 0.6, 0.9 ND).
- Because the 85N filters combine conversion and ND, one filter does both jobs outdoors on tungsten stock: an 85N6 behind the lens saves a separate ND (stop loss includes the ND).

### 6.3 Light-balancing filters (small shifts)
Use with a colour-temperature meter when the source is a bit off from 3200K/3400K (p.125):
- Bluish 82 series (cool a too-warm source, i.e. take lower-K light up to 3200K): 82 (1/3 stop) takes 3100K to 3200K; 82A (1/3) 3000K to 3200K; 82B (2/3) 2900K; 82C (2/3) 2800K; combinations 82C+82 (1 stop) 2720K; 82C+82A (1) 2650K; 82C+82B (1 1/3) 2570K; 82C+82C (1 1/3) 2490K; all to 3200K.
- Yellowish 81 series (warm a too-blue source, i.e. take higher-K light down to 3200K): 81 (1/3 stop) 3300K to 3200K; 81A 3400K; 81B 3500K; 81C 3600K; 81D (2/3) 3700K; 81EF (2/3) 3850K, all to 3200K. (Inference, not stated by Kodak: the 81EF listed in the filter checklist, p.187, is the usual extra warming for cool daylight on top of the tungsten-stock 85.)
- (The guide also gives the equivalent values to 3400K for photoflood-balanced film.)
- The nomograph (p.125-126) lets you lay a straight edge from source K to target K and read the filter; it is a quick lookup, but the table values above are the same data.

### 6.4 Other correction/creative filters
- CC (colour compensating) filters: letter = colour (C, M, Y, R, G, B), number = density; CC20Y = 0.20 density yellow. Used singly or combined for fine colour corrections (p.125).
- Magenta/green: a colour-temperature meter in CC mode reading "30M" means it sees a green spike (typical of fluorescent or sodium vapour) and calls for a strong magenta correction; try a full minus-green gel in front of the meter and re-read. Red/blue: in colour-temperature mode, a 5500K reading with tungsten film means an 85 in front of the receptor should bring it to about 3200K (p.26).
- Correlated colour temperature (CCT) applies to non-incandescent sources (fluorescent, metal halide, mercury, neon, HMI). Kelvin only describes what the eye sees, not what film records, so two sources of the same Kelvin can photograph differently. Fluorescents have a discontinuous spectrum, so a Kelvin figure alone is an unreliable basis for choosing a filter (p.26).
- UV/haze: film is more sensitive to UV than the eye, causing a blue cast on distant landscapes, snow, water, open shade; a 1A skylight filter reduces the cast and gives slight haze penetration (p.126). (Film itself has a UV-absorbing layer, p.31, but UV still matters in the scene.)
- Polarizer: filter factor 4, i.e. 2 stops, regardless of rotation. Strongest effect at 90 degrees from the sun; avoid panning with it because the sky darkens and lightens across the frame. Cannot darken an overcast or misty sky; effect is weaker at the horizon and near the sun (p.126-127).
- Enhancing filters: remove narrow bands (mainly the muddy brown/orange next to red), intensifying reds and, less so, greens; for foliage, desert, aerials; can affect skin tones (p.128).
- Coral filters as soft alternatives to the 85: graded 1/8 to 8, each step about 250K of correction; usable to keep a scene incrementally warmer or cooler, or to counter the changing sun during a scene. Straw is another alternative (p.128).
- Creative warm filters: Tobacco, Antique Suede, Chocolate (grades 1-3); cooling: tropic blue, sapphire, storm blue, grape (p.128).
- Graduated filters: ND grads darken sky to hold clouds without colour shift (hard edge for flat horizons, soft for general use, attenuator when the transition is hard to hide); colour grads (blue, sunset) and combination grads exist (p.129).
- B/W contrast filters (if shooting B/W): panchromatic film is more blue-sensitive than the eye, so a blue sky can expose as bright as clouds. Yellow (Wratten 8) matches eye perception, orange darkens sky more, red the most (p.129).
- Every lens filter needs exposure compensation; film data sheets list factors for common filters (p.123-124). The guide says to check by test when stacking filters.

### 6.5 Neutral density table (p.128)
Density / transmission / factor / stops: 0.1 / 80% / 1.25 / 1/3; 0.2 / 63% / 1.5 / 2/3; 0.3 / 50% / 2 / 1; 0.4 / 40% / 2.5 / 1 1/3; 0.5 / 32% / 3 / 1 2/3; 0.6 / 25% / 4 / 2; 0.7 / 20% / 5 / 2 1/3; 0.8 / 16% / 6 / 2 2/3; 0.9 / 13% / 8 / 3; 1.0 / 10% / 10 / 3 1/3; 1.0+0.1 / 3 2/3; 1.0+0.2 / 16x / 4; 1.0+0.3 / 4 1/3; 1.0+0.4 / 4 2/3; 1.0+0.5 / 32x / 5. Rule: each 0.3 = 1 stop. Values are approximate; stacking needs a test.
- Purpose in motion picture work: lets you use a large aperture in bright sun or with fast stock to keep shallow depth of field instead of stopping down (p.127).

### 6.6 Lighting gels (p.130)
- Gels split into colour-correction gels (colour temperature conversion) and creative colours. "Theatrical" colours are more saturated than film-specific ones ("party gels").
- Heat and light fade gels. The closer the gel is to the lamp the faster it fades. Mount in a frame on a C-stand with ventilation to extend life; replace faded gel, because a faded gel changes your colour balance between takes.
- Use swatch books to compare transmission and see spectral curves.

## 7. Shutter angle, frame rate and film-gauge-specific on-set facts

- 24 fps with 180 degree shutter = 1/48 s exposure. A 90 degree shutter halves exposure (compensate one stop), faster action is frozen, motion blur reduced (p.65).
- The guide says some older HMIs flicker and need a 172 degree shutter angle to eliminate it (p.65). (Flicker-free ballasts later made this largely unnecessary; always test.)
- On ramps, an electronically adjustable shutter must change with frame rate to keep exposure constant (p.65).
- T-stop vs f-stop: use T-stops. Wide lenses give a steadier hand-held look and make camera movement less noticeable (p.67).
- Depth of field gets shallower with: larger format, wider aperture, longer focal length, closer focus distance (p.69). Hyperfocal: focus at the hyperfocal distance and everything from half that distance to infinity is acceptable. Example table, 35 mm, 50 mm lens, circle of confusion 0.001 in: hyperfocal distance 230.7 ft at f/1.4; 161.5 at f/2; 115.3 at f/2.8; 80.7 at f/4; 57.7 at f/5.6; 40.4 at f/8; 29.4 at f/11; 20.2 at f/16; 14.7 at f/22; 10.1 at f/32 (p.70). Circle of confusion: 1/1000 or 1/2000 in with sharp lenses and contrasty light; larger (1/500 in) with weaker lenses or effects filters (p.68).
- Double-system sound: 24 fps constant; slate every take (p.70, 88).

## 8. Push, pull, flashing, bleach bypass, cross-processing

General rules (p.143): these alter colour reproduction, speed, contrast, fog and grain, often unequally in the three layers, and are not reversible. Discuss with the lab beforehand, test, and use the same lab throughout.

**Push (rate faster EI, lab extends development) (p.145)**
- Use: under-exposure by choice or accident; low light.
- Look: higher contrast, colour imbalance (curves no longer parallel, particularly shadows/highlights), more grain, smoky or even blue shadows (the yellow record changes).
- Theory vs practice: two stops under needs a two-stop push in theory, but the lab may advise a two-stop push for a stop-and-a-half underexposure. Ask the lab what increments they offer and how current stocks react.
- Early history: the term comes from pulling a rack of film out of the tank in the 1920s-30s to check by safelight (p.12).

**Pull (over-expose, shorten development)**
- Use: reducing grain, a special soft look, or rescuing overexposure.
- Look: lower contrast and a flat image with less grain but less saturation; weigh the trade-off.
- Contrast is controlled by development time while keeping temperature, agitation and developer activity constant: longer development = steeper curve, mostly in the straight line and shoulder; the toe stays nearly constant (p.51-52).

**Flashing (p.146)**
- A small uniform pre-exposure, done in camera or at the lab, that opens up shadows: lowers contrast, simulates more toe speed, and re-opens shadow areas filled in by silver retention. The toe is where colour negative records shadow information.

**Silver retention / bleach bypass / skip bleach (p.143-144)**
- Silver left in the film by skipping or partially skipping the bleach. Result on colour negative: higher contrast, less saturation, blown highlights, loss of shadow detail. Tell wardrobe, make-up, props, because dark tones record as black and saturation is lost.
- Preferably done at the duplicate-negative stage to protect the camera negative; many now do the same look in a DI.

**Cross-processing (p.146)**
- Reversal film put through a negative process (for example Ektachrome in ECN-2 instead of E-6): higher contrast, saturated and distorted colours. Actual speed unknown, so test exposure; keep the same lab for all cross-processing.

## 9. Storing, handling and shipping raw stock and exposed film

**Temperatures and humidity (p.101-103)**
- Raw stock: ideally 13C (55F), RH below 60% for up to about 3 months (the table says short term under 6 months at 13C, below 60% RH). Longer than 6 months (or critical uniform use): -18 to -23C (0 to -10F), RH below 50%. Kodak recommends exposing and processing within six months of purchase.
- Exposed, unprocessed: process promptly to avoid latent image regression (loss of speed and contrast). If delayed, refrigerate; freezing exposed film at -18C is only for a few weeks at most and with possible quality loss.
- Warm-up before opening a cold can (to avoid condensation, telescoping): 16 mm about 1 h for a 14C rise and 1.5 h for a 55C rise; 35 mm about 3 h and 5 h. Keep the can sealed until above the dew point. Room temperature target 21 +/- 3C.
- Keep film cool until just before shooting. Never leave film in closed cars, parked aircraft or ship holds (60C / 140F reached). Avoid sunlight on cans and magazines.
- High humidity: mould, ferrotyping. Low humidity: static marks, buckling, curl. If shooting is delayed by a day or more, take part-used magazines off the camera and put them in a moisture-tight dry chamber; after exposure return the film to its can and re-tape immediately. Moisture leakage is worse for cans with little film. Seal rolls in a second plastic container if keeping them over a month in high humidity (60%+).
- Gases and vapours (mothballs, solvents, exhaust, ammonia, etc.) desensitise or fog; keep film away.

**X-ray and airports (p.103-105)**
- Never put film in checked luggage (higher energy x-rays). Request hand inspection for all origination film; testing showed fog even after a single x-ray scan, which flattens the toe and reduces shadow detail. Explosive trace detection is safe and can accompany hand inspection.
- Low-dose carry-on scanners are "relatively safe" up to about EI 200 motion picture film, but effects are cumulative across multiple airports; avoid all scanning if possible. Faster stock is more susceptible: EI 50 is safer than EI 500.
- Lead bags no longer help (inspectors raise intensity when they cannot see inside). Bring a light-tight changing bag so inspectors can open cans, and call the airport security office in advance. Label "Contents: Unprocessed photographic film. Please do not x-ray." The FAA gives US air travellers the right to request non-x-ray inspection.
- Couriers (FedEx, DHL, UPS) on domestic routes typically hand-inspect; freight on passenger aircraft internationally may be high-intensity x-rayed, so label "DO NOT X-RAY". Direct routing preferred. Process film in the country where it is exposed where practical, and have it imported by an approved carrier.
- Ambient background radiation also raises fog and grain, more on fast stock, even frozen, past about six months.

**Processed film (p.105-107)**: colour 21C and 20-50% RH short term, 2C and 20-30% RH long term. Handle by edges, keep equipment clean (damage in order of frequency: projectors, editing equipment, cleaning equipment, telecines, printers, cameras). Ultrasonic cleaning is the preferred method; never use carbon tetrachloride, methanol or ethanol. Scratches: liquid-gate reprint, re-wash (RW-1) for light emulsion scratches, lacquer for base scratches. Long-term keeping: wash well, clean professionally, wind emulsion-in, store flat in untaped cans.

**Film length and loading facts (p.93)**: 35 mm cans 100 ft (spool), 200, 400, 1000 ft; 16 mm 100 ft (spool), 200 (A-Minima only), 400, 800 (needs special magazine); 65 mm 1000, 2500 ft. 35 mm runs 90 ft per minute at 24 fps, 16 frames per foot; 16 mm 40 frames per foot. Load and unload spools in subdued light (p.187). The film can label's 12-digit code gives film type, emulsion batch and roll/part number; the emulsion number also appears on the can tape (p.98).

## 10. Camera crew, loader and on-set paperwork (practical points)

- Camera crew should arrive at least half an hour before call, camera built and positioned roughly for the first shot (p.89).
- The loader (2nd AC) keeps the changing bag or darkroom immaculately clean (dust and hairs on film), cleaning several times a day; the camera report/lab sheet must be legible and accurate, otherwise the negative cannot be matched for cutting. A good paperwork reputation is why production approves a DP's loader nomination (p.88).
- After each printed take the focus puller gives continuity the focal length, focus and stop (p.89).
- Low-budget crew: DP lights and operates, with a focus puller/loader, one lighting tech, key grip and best boy (p.90).
- The lab instruction sheet should state: film type and quantity, process required (flag specials: push, pull, flash), dailies/rush printing and transfer needs, production contact, delivery address (p.141).
- Equipment checklist (p.187-188) highlights: Gray Card Plus, camera reports, 6+ spare cores, empty cans, black lab-pack bags, changing bag/tent, 85 / 81EF / full ND set, gaffer tape (not duct tape), canned air, slate, backup body for remote shoots.

## 11. Aspect ratios and formats (p.36-44)

- Aspect ratio = width / height, independent of film gauge. Written as 1.78:1 (film) or 16:9 (video).
- Common ratios: 1.33:1 (4:3 TV, also regular 16 mm and Super 8); 1.37:1 (Academy sound aperture, standard from sound until CinemaScope in 1953); 1.66:1 (native Super 16, common in Europe); 1.78:1 (16:9 HDTV); 1.85:1 ("flat"); 2.40:1 ("scope", from 2.35:1 CinemaScope; anamorphic 2x squeeze); 70 mm 2.2:1; IMAX 1.43:1.
- 35 mm formats:
  - 4-perf is standard; frame for the final ratio and extract 1.37, 1.66, 1.78 or 1.85 from the frame.
  - 4-perf scope: shoot anamorphic (2x squeeze); the whole frame becomes 2.40:1 when unsqueezed.
  - 4-perf Super 35 uses the full frame (including the sound area); a 2.40:1 extraction is made in the intermediate, optically or digitally. For 1.85 shot on Super 35 the image must also be resized for the release format.
  - 3-perf (made for TV) removes the interframe space and saves 25% film; viable for features through DI. 1.85, 1.78, 1.37 can be taken from it; check how your camera centres the frame.
  - 2-perf (Technoscope) is for 2.40:1 with minimum film; must be enlarged optically/digitally into an anamorphic intermediate.
  - VistaVision: 8-perf horizontal, aperture about 1.5:1 (37.7 x 25.2 mm), mostly for VFX plates.
- Super 16: same height as standard 16 but extends into the perforation area (use single-perf film), native 1.66:1, nearly 16:9; usually 1.85:1 is taken when blown up to 35. Cheaper than 35 mm with comparable quality for TV and low-budget features; kit is smaller (cameras as light as 4.5 lb / 2.4 kg); Kodak positions it as future-proofing for 16:9 HD. Double-perf stock is for high-speed 16 mm cameras and can only be used for 1.37:1, not Super 16.
- Hard mattes in camera or at the printing stage mask unused area. Shoot the aspect ratio you need: shooting 16:9 when you need 4:3 cannot be fixed in post (p.73-74).
- Widescreen to 4:3 TV options: squeeze (distorts), pan and scan, or letterbox (p.181-182).

## 12. Lab practice, dailies and the finishing chain

- Choose the lab and talk to the lab manager before shooting; put the plan in writing (a purchase order); tell them your film types and special techniques; size trade-off: big labs cheaper and more complete, small labs more custom attention; consider the shipping distance for daily communication. Overnight courier usually returns dailies within 24 hours (p.77-80).
- Process: colour negative uses ECN-2 (prebath, remjet removal, develop, stop, bleach, fix, wash, final rinse, dry); print films use ECP-2E. Good labs check temperature, time, replenishment, keep daily records and run control strips (p.142-143). Ask your lab about their process control and consistency.
- Dailies: one-light (standard printing light, assumes correct exposure, most common) or timed/graded (average per camera roll). Video dailies are cheaper but poor for judging focus and exposure; some features ask for both film and video dailies so DP and director can verify the negative while editors work from video (p.159-161).
- Remjet is removed at the start of processing; the antihalation layers protect against halation (bright highlights bleeding into the surrounding area) and light piping at film edges (p.31-32).
- Colour negatives look orange because of built-in coloured couplers (automatic masking); do not be alarmed (p.59).
- Post paths: photochemical (answer print, interpositive, duplicate negative, release print) or DI (scan once, conform digitally, grade, record out). In DI the camera negative is scanned once and archived intact; scan handles (extra frames) so cuts can be adjusted; 2K is the industry standard (2048 px wide, about 12 MB a frame), 4K (4096 px, about 48 MB) for effects and detail (p.172-174).
- Scan at the highest practical resolution; clipped highlights cannot be fixed in post; wrong aspect ratio cannot be fixed in post; discuss workflow with the post house before shooting (p.73-74).
- KEYKODE: every foot of 35 mm (every half foot of 16 mm) carries key numbers and bar codes; log them in telecine; the database ties time code, key numbers and 3:2 pulldown to every frame (p.149-155). The 3:2 pulldown (2:3:2:3) maps 24 fps film to 30 fps video; PAL is usually run 25 fps film (4% faster). Digital editing to a film cut list needs the pulldown flagged.

## 13. Lighting basics

Standard three-point roles (key = exposure, fill = contrast, back = separation); soft vs hard is independent of intensity; use negative fill, silks and bounce to shape daylight (p.133-138). Ratios are in section 4.

## Checklists and rules of thumb for the set

1. Tungsten stock + 85 outside (lose 2/3 stop). Daylight stock + 80A under tungsten (lose 2 stops). Pick the stock for the dominant source.
2. Under 85: meter with EI reduced by 2/3 stop (500T is about EI 320 with an 85). With 80A on daylight stock, reduce by 2 stops. (Derived from the filter factors above.)
3. Add every filter factor (stops add): polarizer 2 stops; ND each 0.3 = 1 stop; 85N3/N6/N9 = 1 2/3, 2 2/3, 3 2/3 stops.
4. 180 degree shutter at 24 fps = 1/48 s. A 90 degree shutter costs one stop: enter half the EI in the meter.
5. Meter incident for faces/key; use a spot to check ratios and highlights. A spot reads everything as middle gray; correct for white or black subjects.
6. Err toward more exposure on negative (denser, finer grain, richer blacks, more saturation). Under-exposure costs grain, saturation, black density and sharpness, and cannot be corrected without trade-offs.
7. Ratios: key:fill 2:1 = 1 stop, 4:1 = 2 stops, 8:1 = 3 stops, 16:1 = 4 stops. Night scenes: fill at least 2 stops under key. Wider scene range uses up latitude.
8. Shoot the Gray Card Plus at the head of each roll and at each big lighting change, lit like the subject; light it separately in cross/backlit set-ups; use it to flag intended grading (over-expose card to darken the grade, under-expose to lighten).
9. Do not push or pull, flash, bleach-bypass or cross-process without talking to the lab and testing first; results cannot be reversed. Warn costume, make-up, props before bleach bypass (it crushes dark tones and removes saturation).
10. Push = more contrast, more grain, smoky/blue shadows; pull = flatter, finer grain, less saturated; flash = lifted shadows, lower contrast.
11. Keep film cool, process promptly, never check film in luggage; hand-inspect; slower stock is safer for x-ray; let cold film warm up (16 mm 1-1.5 h, 35 mm 3-5 h) before opening the can.
12. Use T-stops, not f-stops, on the lens; meters give f-stops; scrims: single about 1/2 stop, double about 1 stop.
13. Gel and light fade with heat: keep gels off the lamp face where possible, replace faded gel between setups, and re-check colour when you can.
14. Frame for the final aspect ratio; hard matte or frame lines in the viewfinder. Wrong aspect ratio and clipped highlights are the two things post cannot fix.
15. Tell the lab in writing: stock, quantity, process, special treatment, dailies/transfer spec, contacts. Log camera reports legibly, since lost paperwork means a lost negative.
16. Check light meters and spot meters over the full range, and test the whole chain (stock, filter, lens, processing, scan) before the shoot.

## Caveats on this source

- Dated: written around the VISION2 / early VISION3 era, 3:2 pulldown, SD/HD telecine and 2K DI. Current practice (digital intermediate always, ACES/LUT workflows, LED lighting, digital cameras) differs; stock names have changed.
- No per-stock sensitometric data, latitude figures, or reciprocity tables: only general guidance. The table of speeds/filters on p.45 is generic and its OCR is scrambled in places.
- Several statements are simplified or loosely worded (for example "EI is about a stop lower than ASA", "10-12 stops latitude", the HMI 172 degree remark); use as orientation, then test.
- Large parts of the book (history, crew job descriptions, KEYKODE, optical printing, glossary, DI explanations) have little direct on-set value and are only summarised.
