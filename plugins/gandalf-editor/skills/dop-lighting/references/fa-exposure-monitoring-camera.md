# Exposure, metering, false color, monitoring and camera tests (Filmmakers Academy deep dive)

Deep-dive notes distilled in our own words from Filmmakers Academy lessons (Shane Hurlbut ASC and
guests): thick-negative exposure on film and digital, false-color IRE targets per look, ND and IR
pollution, monitor calibration and LUT workflow, camera-specific traps (RED, Sony Venice/Burano,
Canon), shooting film. Caption stop fractions are often garbled; ambiguous readings are flagged.
Shutter/flicker note for 50 Hz countries: see fa-camera-movement-rigs.md header.
More: `scripts/search_transcripts.py "<term>" --source fa`.

# Part 1

Notes distilled from Shane Hurlbut ASC and his camera team (Chris Herr, Derek Johnson) plus guests. Everything is organised by on-set situation. Where a transcript number looked garbled by auto-captions I say so in the entry. Stop values are written as T/f-stop readings the way the meter or lens would show them (for example "T2.8 and a half" means halfway between 2.8 and 4).

---

## 1. "I have a monitor, why do I still need a light meter?"

**Situation:** Digital shoot, everything is visible on a calibrated monitor with a LUT, and a producer or young DP thinks the meter is obsolete.

**What he does and why:**
- Treats the meter as a way to build "light memory": read the key, fill, back and ambient on every setup you like so you can reproduce it later. If you love a bar's mood on a monitor, go measure the levels and the Kelvin, and store them.
- Needs the numbers for pickups and reshoots months later. Without logged meter readings and camera Kelvin you are matching blind against the cut.
- Trains the eye: with film he could glance at a face and say "two and a half down" or "three over". Digital monitors and false color are now "the eyes", but the meter is where the eye is trained.
- Calls the meter the way into film exposure just as false color / waveform is the way into digital exposure.

**Numbers in context:**
- Meter must be set to the camera's ISO, shutter speed and frame rate before any reading.
- Meter calibration check: aim a light at an 18% gray card, spot-read the card (got f/5.6), then switch to incident and read the light on the card (got f/4 and 9/10 ~ f/5.6). Agreement means the meter is trustworthy. Professional calibration alternative: send it to a calibration lab in Los Angeles; the spot-versus-incident test is the fallback.
- Sekonic L-758 style combo (incident ball plus spot) is his preferred meter because one device does both.

**Mistakes:** Not logging readings or the camera Kelvin on a scene you may have to revisit ("flying blind").

**Low-budget:** A used Minolta color meter is cheap and a fine place to learn; the Sekonic 800U is the modern recommendation for LED work.

**Source:** [Understanding Your Light Meter: The Basics], [Understanding Your Color Meter: The Basics], [Calibrating Monitor Colors with the X-Rite ColorChecker]

---

## 2. Reading light correctly with the incident ball

**Situation:** You need clean key, fill and back readings on a person, and the ball keeps picking up the wrong sources.

**What he does and why:**
- Hold the meter next to the actor's face, pointed at the source being measured. Look into the dome: if you can see the reflection of the fill or back light in it, the reading is contaminated. Shade it with your hand so only the intended source remains.
- Two hand techniques: cup the ball tightly, or hold the hand away from the ball and block only the unwanted source. Cupping too hard starves the meter of the light you do want.
- To read fill, do the reverse: make sure only the fill source (round reflection) is seen in the ball and the key (rectangle reflection) is blocked.
- Prefers the ball over a flat disc because light arrives from everywhere (sky above, bounce below); a flat disc misses the top light that shapes a face.
- Day exterior triad he reads before the sun is lost: (1) skylight with the ball pointed straight up and hand cupped, (2) ambient fill with the meter turned away from the sun and the sun shaded off the dome, (3) sunlight with the meter aimed at the sun. He computes the stop difference between sun and ambient in his head; that ratio is what he recreates later for inserts or close-ups after the sun is gone.

**Numbers in context (twilight example, film):** a card 1.4 vs 1.4 3/10 reading showed a silver card added only about half a stop to the face, which was all that was needed to keep eye light going.

**Mistakes:** Letting the fill's reflection into the ball while reading key; reading the whole scene instead of the face when exposing twilight.

**Source:** [Understanding Your Light Meter: The Basics], [Exposing Motion Picture Film Masterclass]

---

## 3. Color temperature reading and green/magenta control

**Situation:** You need to know what a light, a practical or the sky really is, and clean up LED green.

**What he does and why:**
- Minolta-style color meter has two functions: K (Kelvin) and CC (green/magenta). Plus numbers on CC = green, minus = magenta. Keep the meter close to the source, cup the disc so ambient and bounce do not pollute it.
- Daylight is bluish, tungsten warm; balanced tungsten = 3200K, balanced daylight = 5500-5600K. A household clamp-light bulb read 2730K, about 500K warmer than 3200, with a slight magenta of minus 1. To imitate that on a 3200 fixture he would add half CTS.
- Day exterior color reference collected to match day for night or a late add-on (all taken in one example day): skylight 9350K, day fill ambient about 6000K, sun at sunset 5350K (winter light is warmer; summer closer to 5500-5600). Take these readings during the day so you have the "playbook" when the sun disappears.
- LED sources under roughly 95 CRI are green and feel false. Example: a prosumer LED measured +9 green at 6950K. Each layer of quarter minus-green brought it down: +6 (6600K), +3 (6350K), then -1 after the third layer (6150K, which is 650K colder than daylight balance, because magenta gel also warms/cools the reading).
- Film tolerated about +4 green before it registered; digital sensors show +1 to +2 green clearly. Magenta of -3 to -4 barely registered on film but -2 shows strongly on digital. He dislikes pink skin and prefers yellow-red skin.
- Prefers CTS (golden) over CTO (too orange) for warming.

**Low-budget:** Ordinary Philips 6000K fluorescent bulbs have little green and can stand in for daylight Kinos. Home fluorescent fixtures plus daylight gel also work.

**Source:** [Understanding Your Color Meter: The Basics], [How To Light and Expose a Bar Scene: Coors Light Part 3]

---

## 4. False color: how he uses it and the IRE zones per look

**Situation:** Lighting to the eye on a digital camera and wanting objective confirmation on skin, windows and backlight.

**What he does and why:**
- Prefers false color over waveform and over zebras. On the Flanders monitor he can slide the gray band of the false-color scale up or down, which no other monitor he knows allows. He parks the gray where the subject's skin should sit and lights until the face is gray, so the face reads as correct exposure.
- Works with the monitor's look untouched: false-color adjustments do not change contrast or brightness of the display, they only educate the eye.
- Also looks at black level on a side column near 3 to 5 IRE to see whether shadow detail exists; top end scale kept just below 100 so anything hot shows as red/orange.
- Uses false color to judge distractions: a window that was too hot pulled his eye away from the actress, so he took it to about 70% on its dimmer. Same for a backlight that made hair "burst into flames": brought down so it displayed gray/warm edge instead of orange.

**Numbers in context (IRE targets by look, Flanders, Rec 709 with his LUT):**
- Red Dragon, normal "one stop over" skin: 45-55 IRE (at T2, 320 ISO, key overexposed about a stop, fill about two stops under).
- High-key, glamour ("George Hurrell" feel): skin 65-75 IRE; checked a cheek at about 72 on the waveform. Hard unflattering light pushes the forehead sheen past 70 and it will clip if you add a diffusion/glow look in post.
- Low-key bar: gray tones 25-35 IRE for faces with fill dark and bokeh/highlights doing the work; if people sit near light sources, 45-55; Coors bar scene faces were held at about 30-40 IRE (daytime-feel bar) and in the 20s for a night bar.
- Green or blue screen: slide the gray to 25-35 IRE; when the whole screen turns uniformly gray it is balanced, about one and a half to two stops under, and it will not bloom or wrap.
- Canon C-line (his C500 rules): skin 45-55 IRE rather than Canon's own 32 IRE mid-gray recommendation; the sensor is lively at 50-55 and can be pushed to 70 in post.
- Film-minded rule: he wants middle gray 50, skin about 70 on Alexa, F65, Dragon, but not on Canon.

**Mistakes:** Believing zebras tell you anything about look; leaving the display with false color on when judging mood; trusting a bright window because "it looks pretty".

**Source:** [How to Read False Color: Overexposed Lighting Scenarios], [Flanders Monitor Setup & Calibration], [How To Expose Your Canon Cinema EOS Camera Platform], [How To Light and Expose a Bar Scene: Coors Light Part 3]

---

## 5. Exposing Canon Cinema EOS (C100/C300/C500)

**Situation:** Shooting a Canon cinema camera and being tempted to follow Canon's default Rec709/"view assist" workflow.

**What he does and why:**
- Canon's suggested approach underexposes the digital negative by about 1.5 stops on average. On Need for Speed he followed it and ended up with a whole film that needed heavy noise removal in post.
- Instead: set the camera internally to Rec709 for the viewfinder, but send C-Log out on every external monitor and apply the Rec709 LUT on his Flanders (CM/DM250 class) monitors. Rec709 preferred over P3 (yellowish whites).
- Aims skin at 45-55 IRE, not Canon's 32 IRE for mid gray. He wants the sensor to have something to give.
- Treats the camera as film: it needs finesse and a thick negative; "set and forget" is wrong.
- Never exposes only off the 4-inch clamshell or a 7-inch OLED: too small to catch faces, floor details and cables that will show on a 60-foot screen.
- Test results (own camera tests): in a high-key studio setup, skin tones at 60-65 IRE looked best and alive; going down to 20-25 lost vitality. In a dim bar, native ISO (about 850 ISO) looked most balanced and had room; 30-35 IRE faces at 2000 ISO versus down to 15-20 were compared. In a backlit day exterior, the face was kept at 25 IRE to protect highlights and then brought back to the 50-55 feel to confirm the sharpness difference.
- Key-over-fill setup in those tests: key one and a half stops over for high key; key two and a half under for a bar.

**Mistakes:** Following manufacturer suggested exposure blindly; using only a tiny monitor to judge face lighting.

**Source:** [How To Expose Your Canon Cinema EOS Camera Platform]

---

## 6. "Thick negative" philosophy and how far you can push

**Situation:** Deciding where to expose a log/raw digital sensor, and how much recovery you really have.

**What he does and why:**
- Likes a thick (slightly over) negative on both film and digital: more range in the grade, richer blacks. Directors sometimes approve a stark silhouette on set and then ask for shadow detail in the edit bay, and a thick negative lets you serve both.
- Practical approach on film: rate the stock about two thirds of a stop slower than box speed (500 ISO stock metered at 320, or 200 metered at 125/160 with filter compensation) so every filter factor and shutter change keeps you overexposed. On digital he tests 800 ISO meter then opens about two thirds: a side-lit key metering 4.5 was exposed at T2.8 and 8/10 ish (two thirds over).
- Builds a contrasty LUT on purpose: a LUT that clamps blacks makes you add fill and open up, so the actual negative is fatter. Gray card lit to 48-52 IRE under his LUT looked "dark" on the monitor but meant roughly half a stop more exposure than a naive look.
- The colorist/DIT guest agreed: a fatter negative protects the back end, but under-exposure can be an aesthetic choice for grain or color response.

**Numbers in context (Sony Burano / Venice 2 / F55 skin test, 3200K key, fill at 3600K, ND6, lenses at T2.8):**
- Two stops over: pulled back in grade, Burano and Venice 2 held with no trouble; F55 clipped highlights earlier and lost c-stand texture, looking flatter.
- One stop under: brought back cleanly with no visible noise (blue-only channel view used to look for fixed-pattern noise).
- Two stops under: noise started to crawl on a gray wall and saturation got muted.
- Three stops under: muddy, color and skin tone depth lost, noise obvious.
- Conclusion given: roughly +2 / -1 to -2 is usable on these cameras; stay near +2/3 as a base.

**Colorist's view (Digital Exposure with Negatives):** test your camera ahead of time. Two stops over can be pulled back, four and a half over clips and bands with no color range in faces; three to four under shows noise and a color shift because that part of the curve is different. The further from nominal, the harder it is to match. Slightly over is usually safer than under, but monitor the log signal and waveform for clipping.

**Second unit / insert matching example:** main unit half a stop over and second unit one and a half under. Matching meant lifting gamma and gain (not lift), adjusting color balance, and sometimes degrading the good shot slightly so both blend; focus on skin tone and performance first, then the room.

**Source:** [Exposing Motion Picture Film Masterclass], [Sony Burano Demonstration], [Digital Exposure with Negatives]

---

## 7. Exposing motion picture film (35mm, 16mm, Super 8)

**Situation:** Shooting film, either for a DI or for a photochemical finish, with no false color and a black-and-white video tap.

**What he does and why:**
- The meter is the only truth. Video tap is for composition only (it ignores filter factor, frame rate and shutter angle). He keeps his tap black and white, since he learned that way.
- Stocks named: 50D (5203 / 7203) daylight; 250D (5207 / 7207); 200T (5213 / 7213); 500T (5219 / 7219). Tungsten stock outdoors needs an 85 filter; daylight stock under tungsten needs an 80A. Reversal film gives a limited range, punchy supernatural color, and unique overexposure; negative gives more range.
- Latitude: film has about five stops under and eight over of usable range (he says 13.5 in total at one point; the five/eight split is the one repeated). He adjusts his eye to film ratios rather than digital ones (his digital numbers: 7-9 under and 6-8 over). Overexposure on film "blooms and halates" organically, whereas digital clips; he used that on Terminator Salvation by blowing out the hangar door while still getting hardware detail.
- Rates film about two thirds of a stop over every time so the negative is thick.
- Keeps filters as close to the lens as possible to reduce reflections and prefers combo filters (85+ND) over stacking several pieces of glass; if reflections dance from car chrome or lamps, use an anti-reflection (ARF) tilted tray (angled 10-15 degrees down or up).
- Close the viewfinder shutter on locked-off wide shots so sunlight does not leak into the eyepiece and flare the film.

**Numbers in context (filter factors; read them with the spot meter because every maker differs):**
- 85 filter: about half a stop (he later rates 200T at 125 for the 85, which is two thirds).
- 85 + 81EF together: about two thirds of a stop (twilight example, rated 160).
- 80A: his demo read a stop and a half loss (quoted elsewhere as a stop and 7/10, so the figure is inconsistent in the captions).
- 81EF: about half a stop; adds roughly 200-300K warmth and acts as a 4300K-style "middle" balance between daylight and tungsten.
- Color enhancing (didymium) filter: about 8/10 of a stop.
- Orange B&W filter: about a stop and a third (a stop and a tenth quoted for another).
- ND grad / attenuator: attenuator midpoint about a stop and a half; very bottom a stop and a third.
- 45-degree shutter (drum battle scenes) costs two stops of exposure; new meters let you enter shutter, frame rate and filters directly so the ISO is not manually reduced.
- Sky metered eight stops over is white on film; for any blue keep it five to six stops over, hence grads and attenuators.

**Day exterior setups from the demo (always at 24 fps, 180 degree):**
- Backlit, daylight stock (50 ISO, ND6 in the closest tray): sun backlight read 4.3; fill from a big 12x20 bounce about T1.4 on the face. Plan: backlight one and a half to two stops over key exposure, face one to one and a half under (for darker skin only one under). Example: backlight 4.3 to expose at 2.5.
- Backlit with tungsten stock plus 85 and ND: using a combo 85 ND 1.2, backlight read 2.8 and 7/10, fill 1.4, so exposure 2.5 gave backlight 1.5 hot and face 1.5 under. First attempt with ND6 had a 5.6 - T4.5 stop, too deep, so he went to a higher ND to be shallower.
- Side-lit with 50D: meter read 16 and a half at 50 ISO, so he added an ND1.5 (not IR or hot mirror because film does not need them). Key 2.8 and a half, fill built with a bounce from the same side as the camera (not opposite) to about 1.6, exposed at 2.8 so key half a stop over, fill two and a half under.
- Side-lit with tungsten stock + 85 + extra ND (1.8 total): key 4, fill 1.4, expose 2.8 and a half so fill is 2.5 down and negative half a stop over.
- Rule of thumb: sidelight on a face outside in sun is about two and a half stops down on the shadow side "every time"; benchmark ratios by genre: horror four down, drama about three, comedy / rom-com about one and a half.
- Backlit exposure: dead back, backlight one and a half to two stops hot; three-quarter back, one and a third to one and a half; face one stop under (one to one and a half; darker skin one). He explains meter use: read the backlight (say 4), then expose a stop and a half under it (about 2.7 for three-quarter) so faces are two stops below the back rim.
- Frontlit: find a dark background to separate (Rat Pack / Semi-Pro example with a dino/6x24 window light and lights killed in the background).
- Blocking twilight: use a building or mountain to hide the sun early so you extend 15-20 minutes of dusk to 20-40. Shoot first in the direction where the hot sky is behind the subject and the still-bright but fading blue sky behind the camera lights the face; at the end of twilight turn around so the hot sunset sky is the one behind camera (face reading about 2.5 versus 1.5 without the card). Doing it in reverse loses the light early. (Caption wording on which compass direction is ambiguous; the principle is: leave the brightest sky behind camera for last.) Use a silver card to throw the blue ambient into eyes; a white card would lose the sky ambience. Add 81EF over the 85 to push a cold 8800K sky toward cyan instead of deep blue. Spot "ball" only on the face; do not read the whole scene.

**Mistakes / do differently:** Using a flat disc (misses top light); letting twilight start on the wrong side; relying on the video tap; mixing manufacturers' filters and assuming a published factor.

**Low-budget:** Buy short ends and re-cans for music videos (trust the loader who recanned them); use a Bolex H16 film camera for grain instead of grain overlays (cheap, wind-up, 500T used, needs a meter).

**Source:** [Exposing Motion Picture Film Masterclass], [Cinematography Essentials: Crafting an Altered State of Mind]

---

## 8. Backlight, side light and fill ratios on digital (Burano/Venice-era thinking)

**Situation:** Setting a key-to-fill ratio and a backlight level so the picture looks natural.

**What he does and why:**
- Keeps the backlight a half to a full stop below the key on blonde hair in a controlled interior (Dragon, key T2.8 and fill one stop below the lens, backlight T2.7).
- On exteriors a backlit rim should be hotter than the face (see section 7), but the fill must look like sky ambience (a big 12x20 bounce), not gold reflector boards that seem to come from nowhere.
- Overexposes the key by about one stop on Dragon at 320 ISO, leaves fill about two stops down, and uses false color to confirm.
- In a low-contrast light mood he prefers key two stops down on fill with warm key (about 2600K), cooler fill (about 3000-3600K) and a golden backlight (about 2445K); camera set to 3400K.

**Source:** [How to Read False Color: Overexposed Lighting Scenarios], [Exposing Motion Picture Film Masterclass]

---

## 9. ND grads, attenuators and geared mattebox (holding skies)

**Situation:** Backlit exterior with a sky that will clip or blow, or an interior with a bright window or practical you cannot dim.

**What he does and why:**
- A digital sensor still clips hard, so he uses grads and attenuators even on digital: you cannot recover a blown cloud in a power window. On a photochemical finish the grad is the only way to get color or a darker sky.
- Hard grad for a straight skyline (flat buildings, a clean hillside), soft grad if the horizon undulates. The tobacco grad was Tony Scott's signature.
- Attenuator is dark all the way and gradually lightens, no obvious line, and must be positioned by rotating to place the darkest area over the hot spot (sunlit patch, window, practical, wet asphalt kick, or an LED wall behind performers). Available densities noted as 3, 6, 9, 1.2, 1.5 families.
- 6x6 glass preferred for more travel; 4x5 limits you. Geared mattebox lets the AC slide the grad as you tilt so the clear glass crosses the lens without a visible vignette; use the correct whip for a 6x6 tray (a 4x5 uses a smaller whip).
- Only use if heads do not cross the grad line in the wide.

**Source:** [Exposing Motion Picture Film Masterclass]

---

## 10. Spot meter uses: skin, tints, screens, bright sky

**Situation:** Special surfaces where an incident reading lies.

**What he does and why:**
- Spot is a one-degree reflected reading used for sky, windows, car windows and screens.
- Face bloom: on a film actress with skin issues he metered with the spot until the face was two and a half stops over exposure, which bloomed it softly.
- Car glass: a green-banded Bronco windshield read three stops; limo glass about 1.5 ND (about five stops); a town car had five stops on the back windows, ND6 side windows and ND3 on the front. Meaning: light must be pushed through that much or the passengers go dark; he used a bounce spotted in for the back seat.
- Green/blue screens on film: spot the middle then pan the edges to balance the surface; on digital use false color (sections 4).

**Source:** [Exposing Motion Picture Film Masterclass]

---

## 11. Monitor setup and calibration (Flanders DM220 / DM160 OLED)

**Situation:** Setting up the monitors that serve as the DP's eyes.

**What he does and why:**
- Color space Rec709, gamma 2.4 (2.2 flattens the picture), color temp 6500K, "Judd modified" color matching for OLED, black level video (not data), log mode off, ACES proxy off, video clipping off, custom gamma off, SDI hue adjustment off, RGB gain and bias at 50.
- Brightness mode: studio mode in a dark tent; outdoors mode adds about 30% brightness.
- Embed up to 16 LUTs/CDLs on the monitor. He builds a show LUT in Resolve and stacks CDLs for overcast cool / neutral / warm etc., which makes the monitor the epicenter for a one-person crew without a DIT.
- Function keys: F1 false color, F2 scopes, F4 3D LUT, F5 picture-in-picture (for A and B camera on the same monitor, two per monitor if four cameras), F6 "fast mode".
- Fast mode: the monitor's processing adds about 8/10 of a second delay (he demonstrates with a hand clap). In fast mode it disappears, so use it for lighting cues, iris pulls and focus, but you lose false color and scopes until you leave it.
- HDR simulation (HLG, roughly 300 nits vs 100 nits SDR) shows what a light placed in frame will reveal. On Rim of the World a 24-light Dino with full CTO and 4x4 frame was invisible in SDR but plainly visible in HDR, so he had VFX paint it out and he put a V on the slate. Lesson: if you plan to flare a light in the background, check HDR delivery requirements first.
- Calibrate with the X-Rite probe every two to three months on a show, 20-30 minutes on location instead of a roughly 400 dollar lab fee plus shipping. Warm the monitor 30 minutes, remove the protective Gorilla Glass, remove the probe's cover (leaving the cover on blacks out and effectively bricks the calibration; stop immediately by powering off), center and level the probe, USB into the monitor, reboot after save. Keep the Gorilla Glass back on and the probe locked in its slide afterwards.
- Photograph menu pages before any factory reset so you can restore settings.
- Heat: in 104 degree F New Jersey the monitors struggled, so keep them in shade with a small fan.
- Personalise: velcro tabs with actors' first names, A/B camera, and ND/filter tabs. The tab reminded him an ND6 was in, so he could pull it to gain two stops of depth of field for a hard focus pull.
- Check SDI ports for wiggle once a month.

**Source:** [Flanders Monitor Setup & Calibration], [Calibrating Monitor Colors with the X-Rite ColorChecker], [What is on My DIT Cart: DIT Tech Series]

---

## 12. LUTs, looks and live grading on set

**Situation:** Choosing what to feed the DP's monitor and director's monitor.

**What he does and why:**
- Sends log (C-Log, S-Log3) from the camera and applies the look on the monitor so the recorded negative is clean.
- Wants a LUT with some contrast so exposure decisions feel honest and lead to a fatter negative (section 6).
- Sony Burano has built-in looks: S709, 709 at 800%, S-Log3 (for SDI exposure index in log), warm, cool, vintage, teal and orange. Venice 2 looks the same on S709 only. The vintage and teal looks keep skin tones. He designed his own LUT and gave it to the live stream audience; comparison showed the stock S-Log3.Cine to Rec709 as yellower and more monochromatic.
- Gamut choice: S-Gamut3 fits HDR (Rec2020) and pulls better blue/green screen mattes; S-Gamut3.Cine fits P3 / Rec709 better and gives richer skin/red/orange.
- Wireless LUT box (Teradek Color) rides on the camera and allows live looks over wireless; the traditional Blackmagic HDLink Pro stays on the cart. Both integrate with Livegrade.
- 18% gray and a Datacolor SpyderCheckr chart in frame: gray should show no chroma on a vectorscope, helpful for matching mixed cameras (Canon, Alexa, Red, GoPro on Need for Speed).

**Source:** [Sony Burano Demonstration], [Flanders Monitor Setup & Calibration], [What is in My Tool Kit: DIT Tech Series], [What is on My DIT Cart: DIT Tech Series]

---

## 13. ISO, dual native base, ND and dynamic range on Sony Burano / Venice 2

**Situation:** Choosing ISO and ND on a Sony Cine camera.

**What he does and why:**
- Burano is dual base: 800 and 3200 ISO; two physical circuits, not a software push. Each base has its own ladder of indices. The mistake: dial 3200 on the 800 base and think you are at the high base; you get a lot of noise. The Venice 2 and Burano allow crossover (500 up to 2500 is possible), unlike the first Venice.
- Sensor and latitude: 16 stops claimed (Venice 2 about one stop more than Venice 1 gives better highlight roll-off). Eight-ish stops over and under quoted; gray card read about T2.8 on Burano and about T2.8 plus a third to four tenths on Venice, meaning the Venice looked half a stop more sensitive.
- Burano initially looked slightly magenta side-by-side with the Venice 2; a minus 2 correction in camera (adds green) matched skin.
- Built-in electronic ND: starts at 0.6 (two stops), up to a reported 2.1/2.4-class maximum (caption says eight stops at "2.1", which is garbled). Toggle between presets or variable. Auto ND with AE modes Backlit / Standard / Spotlight (backlit prioritises faces over holding the highlights; spotlight does the opposite). Good for walking in and out of buildings without T-stop changes and keeps shallow depth of field.
- Raw: X-OCN LT internally at 16-bit (versus the older 10-bit); media CFexpress Type B (up to about 1.9 TB; non-proprietary) or Sony AXS (1 TB).
- Boot times: Burano under 4 seconds to record, Venice 2 about 14, F55 about 20.
- APR (automatic pixel restoration) with the lens cap on every day (3 to 15 seconds) and no black shading needed. APR is Sony-only; black shading on these sensors happens continuously from edge pixels.
- Cache recording: records up to 30 seconds before you press the button (31 seconds max, "short" is about 5). Example: waiting for a whale breach at 120 fps.
- High-speed: 30 fps full frame; 60 fps at 6K; 120 fps in 4K Super 35 crop.
- Stabilisation: five-axis with Sony E-mount lenses, three-axis (pitch, roll, yaw) with PL; turn it off on a gimbal; "Active" mode crops in. Full-frame mode leaves less room. Reported warm-up needed for some wide manual lenses.
- Anamorphic de-squeeze built in at 1.3x and 2x (1.5x coming by firmware); for 1.5/1.8 or Caldwell Chameleons ~1.79 use a SmallHD or similar to de-squeeze.
- Burano versus Venice 2 versus F55 skin test: F55 warmer/yellower with harsher highlight roll-off, flatter, less micro-detail in skin; Burano/Venice 2 separate color and shadow tones. Blacks in the F55 looked yellowish and needed cooling.
- Power draw about half the Venice 2; weight about 27.4 lb loaded vs 29.9 for Venice; stripped documentary build about 13.5 lb.

**Autofocus, touch tracking:** transition speed and subject-shift sensitivity are 1-7 scales. At a 2.0 T-stop on a 50mm full frame, transition speed 7 felt like a snap; around 4 gave a "cinematic" smooth rack; 1 was too slow. Subject-shift lock stops the camera from jumping to a glass of water or a passing person.

**Source:** [Sony Burano Demonstration]

---

## 14. Gimbal / Movi prep for RED Dragon and Burano (camera build)

**Situation:** Building a camera for a handheld gimbal or MoVI.

**What he does:**
- Strip the camera to the bare brain; minimum accessories. A lighter body matters because torque on arms and gimbal motors affects long takes (his one-shots ran five to seven minutes between resets, handed off between operators).
- MoVI M15 with Dragon: two points of contact on the bottom plate to stop rotation under focus motor load (convert a 3/8 hole to 1/4-20), battery plate on the back so you slide batteries in from behind, a shorter top plate because the fan module blocks a flat mount, remove the "plus one" module for back clearance, a thin flexible RED LCD cable ("floss"), Teradek Bolt for video, and a 5-inch RED touchscreen on an arm (so camera settings stay controllable) in place of external monitors.
- Burano on DJI RS3 Pro / Ronin 2: right-angle power cable is mandatory, tilt-stage risers when studio plates remain, a side-mounted monitor as counterweight and low-mode monitor, velcro-covered steel plates for fast counterbalance (threaded weights for drone shots), roll arms extended only to about 4 inches because carbon joints get overstressed. Always test each planned shot at prep. Burano with a Sony E-mount zoom on the gimbal can use autofocus (and touch tracking) as a one-person unit; turn off body stabilisation.
- Avoid rebuilding between setups; changing a camera's configuration costs 20-35 minutes.

**Source:** [How to Prep: MoVI M15 with RED Dragon 6K], [Sony Burano Demonstration], [Action Cinematography: Logistics Part 4]

---

## 15. RED Dragon: black shading, heat and fan management

**Situation:** RED camera, long takes, hot or quiet rooms, high speed.

**What he does and why:**
- Black shading samples fixed-pattern noise and bad pixels and subtracts them. Four slots; use the absolute shutter speed (1/48 for 24 fps at 180 degrees) not the angle. Bank multiple: 1/48 (about 24 up to nearly 48 fps), 1/120 (24 up to about 96 fps), 1/12 (under-cranking / 90-degree style), 1/500 (high speed to camera's maximum). Each is stored against a sensor temperature and each takes five to seven minutes.
- Do them with a port cap or metal PL cap, lens off, camera up to temperature (5-10 minutes warm-up, he waited 20), on house power or a fresh battery.
- Core target 60 degrees gave a sensor temperature of about 44-45 degrees; core target 70 gave about 47-49; his "hot room" simulation in a car with the heater on had the sensor creeping up to 51-52. Rental houses are too cool to simulate a hot room.
- Match the black shade to the fan target: switching to a cool black shade while at 70 target put the T indicator in yellow; reset the target to 60 to match.
- Store shades on a formatted RED mag labelled with the camera serial number, never swap between cameras; redo after any firmware update (and avoid updates mid-job).
- Fan modes: adaptive (fine outdoors/music video), "adaptive preview quiet record" (fan drops to 25% while rolling, ramps back after cut), and manual (record speed 25%, preview speed e.g. 60-75% in a hot room, 50% cooler). On a series with takes up to 51 minutes and cuts of only a minute, manual kept the camera cool; core temperature may drift down toward sensor temperature, which buys time. If the T indicator hits yellow/orange mid-take, raise record fan speed by about 5%. Consistent fan noise matters in sound; a fan ramping mid-interview is hard to edit around.
- Core temperature 12-15 degrees above sensor starts pulling the sensor with it (noise, color shift, white pixels).
- Cold locations: do black shades outside on an off day; do not put cameras in a freezer (condensation).

**Source:** [RED DSMC 1 Black Shading Protocol], [DSMC 1 Advanced Heat Management: RED Tech Series]

---

## 16. RED Dragon image-quality traps (OLPF, IR, mounts, flange)

**Situation:** Prepping or troubleshooting RED cameras.

**What he does and why:**
- OLPF (skin tone highlight, low-light, standard, H2O) must match the physical filter installed; the menu does not auto-detect. A wrong setting gives a color shift that is burned into the file and cannot be fixed in post; it can be mistaken for a white balance problem. Verify the physical filter label (or the letter code on the filter when an EF mount hides it) and set the menu.
- Mount screws torqued to 17 inch-pounds; OLPF screws 30 inch-ounces. A hood mount and process trailer shot lost focus in patches because mount screws had loosened by about a turn. Check at the start of each day and after rough shots; use removable (blue) thread lock if you will not swap mounts.
- Flange focus is adjusted with a RED Pro Focus tool and a star chart while the camera is on.
- IR pollution: straight ND filters on Dragon give a color shift; Tiffin IR NDs reduce it; he considers hot-mirror IR NDs a mixed bag; he prefers newer True ND (Band Pro) or Tiffin Natural ND. The Canon platform does not need IR filtration. Film does not need IR NDs either.
- Dragon felt "very much like film": he could go deep in blacks and hot in highlights.

**Source:** [What To Have In Your Red Toolkit: Camera Technician Series], [RED DSMC 1 Owner Operator: What You Need To Know - Part 1], [How to Read False Color: Overexposed Lighting Scenarios]

---

## 17. Shutter angle and frame rate for effect, and flicker

**Situation:** Wanting a stylised motion look, or lights flickering on camera.

**What he does and why:**
- 180 degrees is the default "pleasant" motion blur. For a dreamy, blurred, drug-trip look: 360-degree shutter plus a very low frame rate (about 6 fps, below 12), which smears motion and speeds it up like time-lapse.
- Dual-channel recording idea: one channel at 360 and one at about 11 degrees, combined for an unusual look (only possible if you know the camera's deep menus).
- 45-degree shutter used on drum battles to make hits crisp; it costs two stops and must be metered in.
- Flicker: cheap LEDs flicker invisibly in camera; a DIT found it on three or four shots in a biker bar scene, which had to be reshot. A 144-degree shutter angle fixed it. Always test practical LEDs at the shooting frame rate and shutter before committing.
- Fluorescent and Kino: prefer Kinos with dimming ballasts over wrapping ND6/9/12/1.2 gel, but those cost more.

**Mistakes:** Not testing existing LED fixtures in a location; judging flicker only on set monitors.

**Source:** [Cinematography Essentials: Crafting an Altered State of Mind], [Exposing Motion Picture Film Masterclass], [How To Light and Expose a Bar Scene: Coors Light Part 3], [Sony Burano Demonstration]

---

## 18. Lighting-tool facts that came up with exposure numbers

**Situation:** Choosing a fixture and knowing what it delivers at a given ISO.

**Numbers in context (all at 800 ISO unless noted):**
- 750 W open face (Arrilite): direct f/8 and a half at a fixed distance, about the same as a baby baby 1K Fresnel; bounced from two feet closer into a card gave f/4 and a half, about a stop brighter than the baby baby; CRI 99.7. Poor hard shadow (double shadow from facets) so bounce it; chimera ring for soft boxes.
- 2K open face: direct full flood f/11 and 3/10, roughly like a 5K Fresnel; bounced into poly f/5.6, a 12x bounce would give about f/2.8; double and triple shadows worse than the 750; CRI 99.9; can sit on one household circuit.
- Skypanel S60: 2800-10000K (the LED select went to 6500K), about two to three times the output of a select; at 3200K about f/8 and 6/10 direct (two stops over an LED select), bounce about f/4, daylight bounce f/4 and 2/10, CRI about 95. 170-degree spread works for shallow softboxes and day car fill on a hood. DMX capable and can match gel colors (he programmed chrome orange).

**Source:** [750w Open Face Arrilite], [2000w Open Face Arrilite], [Arri Skypanel S60]

---

## 19. Bar scene exposure and lighting (low-key, practical-heavy)

**Situation:** Large bar with pools of light, very short prelight window.

**What he does and why:**
- Light background first, then walk forward to the talent. 18Ks with full and half CTS for golden shafts, with haze for texture; daylight Kinos (4-ft and 2-ft) with ND9 behind the bar back, 8-foot daylight Kinos with ND3 where only the glow shows, battens as creamy backlight on three planes, string bulbs for bokeh, a real 80-inch OLED playing football as key light on faces, two-bank 4-foot daylight Kino for upglow on the bartender.
- Shot at 800 ISO. Faces held at about 30-40 IRE false color; night bar in the 20s.
- Two gaffers on the day: one prelit a stage while the other lit the bar.

**Low-budget:** No 18Ks: 1200 PARs or M18s for shafts; string bulbs from a hardware store; build battens in a garage; home fluorescent with daylight gel for Kinos; cheap LED ribbon behind bottles and walls; power from two 6500W Honda putt-putts plus house power.

**Source:** [How To Light and Expose a Bar Scene: Coors Light Part 3]

---

## 20. Monitoring chain: wireless, focus monitor, wireless lens control

**Situation:** Getting a picture to video village and the focus puller.

**What he does:**
- Wireless video not arriving (flashing blue light on Paralinx): swap in a spare transmitter from the kit; the red tape on a unit may mean it is faulty; send it back to the prep tech. Label lens caps per lens and lens case with close-focus distance (e.g. 21 mm about 14 inches, 35 mm about 13 inches) and maximum stop.
- Focus monitor: AC's own setup. Green peaking (red bleeds visually), sensitivity around 11 for moving actors, about 7 for quieter work like The Babysitter (20 was too crunchy, 7 almost invisible). Know nose, eyes, ears as the three planes. Keep a 7-inch-class monitor on a C-stand tree, not a 17-inch.
- Arri WCU-4 and lens data: program a lens file at prep (not on set), calibrate motors, enter each focus mark (every half foot near close focus, coarser further out), iris stops one by one (2.9, 4, 5.6, 8, 11, 16, 22 on that lens), and save to the SD card. Smart-lens (LDS) data flows via the camera's built-in MDR on Mini/Mini LF to monitors. Recalibration happens each time the hand unit is powered.
- Motors can be programmed as focus/iris/zoom by tapping the motor; one motor daisy-chains to the next.

**Source:** [Dialing In Wireless Monitoring], [Camera Assistant Series: Setting Up Your Focus Monitor], [How To Calibrate: ARRI Wireless Compact Unit (WCU-4)], [How To Program Iris: ARRI WCU-4]

---

## 21. DIT on set: workflow, data management, tools

**Situation:** Managing media and signal so exposure and color survive.

**What he does and why (Derek Johnson, DIT/digital loader):**
- Camera reports (written scene/take) are the first line of defense; they match the mag. Exposed media goes in one designated case (red box = needs download, green box = verified and reformatted). A band of gaffer tape wrapped around an exposed card physically stops it being inserted into a camera.
- Offload with Silverstack (checksum, xxHash fastest, reports) or ShotPut Pro; offload to the fastest drive first so you can verify and transcode while copying to slower drives.
- Folder structure: project, date (YYYY_MM_DD), then Camera_Original, Audio, Reports, Transcodes (underscores not spaces).
- After verification reformat the mag in a non-native format so any assistant sees "untitled" and knows it is empty; camera then prompts to format (a useful flag). For cameras that do not name rolls (5D/C300 style) rename the card to the roll.
- Label master/backup drives with a label printer and rename them in Finder.
- Avoid bottlenecks: USB 2 reader plus FireWire drive wrecked a first Alexa job; a budget 5400 RPM drive could not keep up with RED; ask for G-RAID (two 7200 RPM, striped) minimum for RED/Alexa raw; Thunderbolt better. Calculate with AJA DataCalc (his example: 5K HD 24 fps REDCODE 8:1 is about 193 GB per hour).
- Day-end reports in PDF/text with clip metadata (ISO, shutter, white balance, size); disk-catalog snapshot of each drive before shipping.
- Mini Recorder (Blackmagic) screen-grabs the SDI feed, including camera menus, per scene and take: later answers "what were the settings on scene five".
- Video hub (Blackmagic Smart Videohub 12x12) routes camera feeds to cart, village, hair/makeup with or without color.
- Readers for everything (SxS, CFast, CF, SD, eSATA via Thunderbolt chassis); universal battery charger; battery backup (UPS) is "DIT 101"; blackout tent over the cart to see the monitor in sun (tie down in wind).
- Computer for RED Dragon: RED Rocket-X card in a Thunderbolt expansion chassis.
- Cart: 36-inch Innovative with brake, lockable drawers; extra belt/bag items: Rosco lens tissue, Olfa scissors, headlamp, red and blue electrical tape for A/B, ND tags on the bag so everyone sees which filtration is in, insert slate, bongo/canopy ties for car-mount cables, torque and Allen sets (metric, standard, star), bailing wire, tape measure for VFX lens height, lighter to warm velcro in extreme cold (20 below).
- Handy second power: 1000 W inverter wired to a vehicle battery saved a Baja shoot when the putt-putt generator failed.
- One run-and-gun portable monitor (BM90) lets him check exposure at a camera on a hostess tray before it drives off, instead of trusting the onboard LCD.

**Source:** [Workflow and Management: DIT Tech Series], [What is on My DIT Cart: DIT Tech Series], [What is in My Tool Kit: DIT Tech Series], [What is In My Set Bag: DIT Tech Series], [What is On My Belt: DIT Tech Series]

---

## 22. Power tie-in and meter check (relevant to light levels and safety)

**Situation:** Tying into house power for lights.

**What he does:**
- Meter the source before tying in: single-phase 240V across the two hots (meter on 500 V range), 120V hot to neutral (200 V range). Observed 240 and 119.6-120. A three-phase box fed single-phase leaves the red leg dead; three-phase would give 110/208.
- Tie ground first (green tape, double knots), add a ground squid so you can energize stands elsewhere, neutral white (double knot), hots black and blue; strain relief with a clove hitch.
- Start testing with 110 outlets before 220.

**Source:** [Tying In and Metering Power: Part 6], [Tying In and Metering]

---

## 23. Planning a one-day, many-camera action sequence on available light

**Situation:** Single-day street lockup, minor actor limited to six hours, low budget.

**What he does and why:**
- Shot available light only; adding 18Ks would have broken the day. Cut the electric crew to about three (gaffer, best boy, one) and moved those man-days to a big pre-rig elsewhere. Used two dollies, five camera bodies, each left in one configuration (techno crane, handheld, Steadicam) because reconfiguring costs 20-35 minutes.
- Shoot the child performer first (6 a.m. call, kid at 7:30), then order the rest by sun direction (morning one way, afternoon the other). Director wanted "high noon" for the Megan scene.
- Use multiple simultaneous angles for physically demanding stunts to avoid ten or more repeats; scout roof access on the tech scout with the location manager.

**Source:** [Action Cinematography: Logistics Part 4]

---

## 24. Camera support tool: the hat trick

**Situation:** Low or high hat shots, quick position changes.

**What he does:** The Hat Trick replaces a plywood hi-hat: folds into a carry-on bag, goes from standard hi-hat height with short legs to low-hat by dropping the legs, taller legs raise it above a hi-hat; legs are capped with rubber feet and do not twist; it can be picked up and re-leveled without grip wedges; Mitchell and ball-head adapters; threaded 3/8 points for rigging. On a truck commercial the director wanted extremely low; it sat about an inch lower than a normal low hat with a 125 prime on asphalt.

**Source:** [Cinematography Tip: Replace Traditional Hi-Hats with the Hat Trick]

---

## 25. Story-driven lighting tricks seen in the music video breakdown

**Situation:** Small budget, small crew, desert location, stylised look.

**What he does:**
- Alexa Mini LF, Tokina Vista primes, black pro mist. Mixed media with Super 16 (Bolex, 500T) for texture.
- Complementary color to draw the eye: orange curtains and fireplace with one blue Aputure Nova (softbox + 45-degree grid) overhead 45 degrees, so the subject is blue in a sea of orange. Grid controls spill so the soft source does not wash the wall.
- Moving gobo (blinds) from a 300D with a spotlight mount, hand-tilted on sticks, speed matched to the song.
- Impromptu silhouette: turn off all lights, block windows with a 4x floppy as negative fill, shoot against a window, about two to three feet between subject and window.
- Double dolly rig (Spike Lee technique): camera, key light (RGB panel with soft box and grid at a toppy 45 degrees) and talent all on one moving platform; 25mm on full-frame in a narrow hallway to exaggerate motion; two 600Ds through windows plus haze for backlit beams.
- Overhead soft source in an 8-foot ceiling: six or seven Astera-style pixel tubes stretched with grid cloth so they act as one source out of frame.
- Blue hour desert: hand-held red 1x1 panel on the subject against blue sky for color contrast; made at "hour 11" so there was no time for a rig.
- Practical lens effects: split diopter and Vaseline on a clear filter (around the edges, 50% opacity, build slowly) for distortion with story motivation (the character is intoxicated).
- Art department asks: thick, gold curtains (not sheers) to avoid overexposure and give texture; crack the center to make a beam through haze.
- Bead board bounce on close-ups gives eye light and shadow return.

**Source:** [Cinematography Essentials: Crafting an Altered State of Mind]

---

# Checklists & rules of thumb

**Exposure and rating**
- Treat the digital file as a negative: keep it slightly thick. Base exposure about two thirds of a stop over on Burano/Venice/Dragon/Alexa-class cameras; test your camera for its clip and noise limits before the job.
- Roughly +2 stops to -1/-2 stops is recoverable on modern Sony sensors; at -3 you lose color and skin depth. Canon C-line: do not follow the manufacturer's low IRE; skin 45-55.
- Never trust a small monitor alone for face exposure and set dressing; verify on a big monitor.
- Use a LUT that is slightly contrasty so you naturally expose a hair over.

**False color / IRE cheat sheet (Flanders, Rec709)**
- Normal skin (Dragon, 1 stop over): 45-55. High key: 65-75. Bar low key: 25-35 (up to 45-55 if lit well). Green screen: 25-35 even gray. Black detail: 3-5.
- Keep window/practical distraction under about 70% of its dimmer.
- Backlight about half to one stop under the key in studio on blonde hair; on exteriors rim is 1.5-2 stops over the face.

**Film**
- Spot meter every filter; never trust published filter factors across brands.
- 5 under / 8 over is the film range; keep sky five to six stops over if you want any blue.
- Side-lit sun faces: about 2.5 stops down; adjust by genre.
- Put filters in the closest tray; use combo filters; use ARF tray for reflections; close the eyepiece on lock-offs.
- Plan twilight with natural blockers and shoot toward the sun last.

**Metering technique**
- Read key, fill, back separately by shading the others, and read skylight, ambient fill and sun before losing daylight.
- Log Kelvin and green/magenta values for every scene that may need pickups.

**Monitoring and DIT**
- Calibrate every 2-3 months; warm the monitor 30 minutes; remove probe cover; keep the Gorilla Glass.
- Use fast mode for cues and iris pulls; false color and scopes are off in it.
- Check HDR simulation for lights flared into frame; flag VFX paint-out on the slate.
- Test any existing LED practicals at shooting frame rate and shutter (144 degrees fixed one case).
- Offload to the fastest drive first, checksum every offload, reformat mags non-natively, one place for exposed media.

**Camera specifics**
- Burano: dual base 800/3200, run APR daily, turn stabilisation off on a gimbal, E-mount lenses give five-axis stabilisation, cache record up to about 30 seconds.
- RED: black shade at the same temperature you will shoot in, match fan target, redo after firmware, check OLPF menu against the installed filter, torque mount screws to 17 inch-pounds.
- Gimbal builds: save weight, right-angle power cables, test every planned shot.

**Shutter and frame rate**
- 180 degrees standard; 360 degrees plus about 6 fps for a smeared dream look; 45 degrees for crisp action (-2 stops); 144 degrees to dodge LED flicker.

**Planning**
- Keep each camera in a single build all day; reconfiguring costs 20-35 minutes.
- Do prep and programming (lens files, black shades, build) before the day; never do it with the crew waiting.


# Part 2

Scope note. Of the 31 files, only 9 contain actual teaching: the false-color lesson, the Flanders monitor lesson, the IR pollution lesson, the focus-monitor lesson, the WCU-4 calibration lesson, the SkyPanel S60-C lesson, the 2000W Arrilite lesson, the 2014-17 podcast "Episode 13" (questions only) and, in part, the Ep 34 / Ep 35 question lists. The rest of the SIC podcast PDFs (Ep 002 to 051) are written-up QUESTION LISTS with timestamps; Shane's answers are in the audio, not in the text. They are summarised at the end as "topics asked but not answered in text", so nothing is invented. Everything below in the situation sections comes from the lessons that do carry answers.

---

## 1. Exposing faces with false color instead of waveform or zebras

**Situation.** Controlled interior, key on a face, you need to judge where skin and highlights sit and be consistent from setup to setup, with a monitor that has false color (Flanders "Lum Coloring").

**What he does and why.**
- He prefers false color to waveform and zebras because a waveform tells you levels but not WHERE in the frame they are, whereas false color lets you move the IRE band you care about and see exactly which part of the image lands there. He sets the grey (the "target" colour) on the skin on the key side and then judges everything else relative to it.
- He builds the exposure by metering lights first and then confirms on the monitor. He uses the false color band as a "ratio" readout on the side panel of the monitor and keeps the black level of the false color around 3 to 5 so he can see where detail still exists in the blacks.
- Workflow when something distracts the eye: look at false color, find the orange/red areas (overexposed), and dim that source rather than flagging it. Example: a bright window/room in the background pulled attention away from the face; he dimmed the background Kino Flo 200 to about 70% and the false color showed less orange and a nicer gradation. Then the backlight battens were hot on blonde hair (orange/red on the hair in false color); he dimmed one batten to 55% and the other to 70% so the hair read grey, matching the skin, leaving a warm edge and a small hot edge separating shoulder from background.
- Rule he states for backlight: half a stop to one stop UNDER the key, and it should look grey (not orange) in false color like the skin.

**Numbers in context (RED Dragon, camera at T2, 320 ISO, "overexposed" high-key-ish setup).**
- Key light metered T2.8 on a camera set to T2 = exactly one stop over. Key = two 400-watt-class Kino Flo Celebs (400Q) with half grid cloth, plus a Kino Celeb 400 DMX.
- Fill metered T1.0 = about two stops under the lens setting (fill = Celeb 400 bounced into a 4x8 foot sheet of insulation board, i.e. beadboard from a hardware store).
- Backlight metered about T2 and 7/10, i.e. roughly half to one stop under the key.
- Color temperature: camera at 3400K; the three Kino Flos through the half-grid cloth read 2590K (key side), the cold bounce fill read 3070K, backlight read 2445K. Net effect: fill a little cooler, key warm, back golden, warm rich skin.
- False color target for this one-stop-over key: 45 to 55 IRE on skin. Without diffusion (harder, closer, "high key") the face read 60 to 70 IRE and looked rawer and less cosmetic.
- Practical lights in the background (a practical plus a Kino 200 in a back room) were used for texture.

**Underexposed / moody version (dim bar look).**
- Same camera T2. Key metered T1.4 = one stop under; the earlier key was T2.8, so the whole key dropped two stops. Blue tones in background, twinkle lights and fluorescents added in background.
- Backlight (blue) read about T7 and a half = about two and a half stops down from lens setting; fill read about T0.5 = five stops under.
- False color target for this: 15 to 25 IRE on skin.
- He then pushed to two stops under by dropping the three key units from 25% to 15% on dimmers; key then read T1.5 = about one and a half stops under on the face. He noticed the blue window in the back was too distracting and dimmed it.

**IRE targets he lists (his own conclusion).**
- Moonlit night: 15 to 20 IRE.
- Bright day exterior: 50 to 60 IRE, sometimes 45 to 55.
- Bar / low-key interior: 15 to 20 IRE.
- Darkened room with window ambience: 25 to 35 or up to 40 IRE.
- The 45 to 55 range is what he calls about one stop over on the RED Dragon; the numbers are camera and gamma dependent, so re-derive them for a new camera (see checklist).

**Mistakes / what he'd do differently.** Don't let a window or a practical sit orange/red in false color: it steals the eye from the face. Don't judge only by eye on a bright monitor. Don't keep a backlight at 100% because it "looks cool": check it against skin.

**Low-budget alternative.** Hardware-store 4x8 insulation board as a bounce for fill; any monitor with false color and an adjustable band plus a handheld light meter.

**Source.** [How To Read False Color On Your Monitor]

---

## 2. Setting up a reference monitor on set (Flanders DM220 / DM160 OLED)

**Situation.** You are your own DIT or have a small crew, and need a monitor you can trust for exposure and colour.

**What he does and why.**
- Color space Rec. 709, gamma 2.4 (2.2 looks flatter and opens up the mids; he stays at 2.4), color temp 6500K, color matching "Judd Modified" because it suits OLED and gives deeper blacks than the alternative (CIE 1931). SDI black level on Video (Data only if the monitor doubles as a computer display). Video clipping, custom gamma, SDI hue adjustment, log mode and ACES proxy all Off.
- He embeds LUTs in the monitor: the monitors accept up to 16 LUT/CDL combos. Method: take the Show LUT (base LUT), apply a CDL in DaVinci, export the combined LUT, load it. His CDL variants cover overcast-cool, overcast-neutral (whiter) and overcast-warm (more golden), each baked together with the show LUT. This is the recommended route if you have no DIT or are a one-person shooter.
- Calibration: previously he sent monitors to a lab at about 400 dollars each. Now he calibrates on location with the X-Rite probe through the monitor's auto-cal (about 30 minutes, you mount the probe on the screen, start, and walk away). Reason: the panels drift with cold and heat; a calibration may hold two to three months. Gains and biases start at 50% before calibration. A "reset factory alignment" option wipes custom settings if things go wrong.
- Luminance modes: Standard / Studio (dark studio) / Outdoor (when you have no shade) / Custom; he stayed in Standard for the demo.
- HDR simulation: the monitor runs about 100 nits SDR; switching to Hybrid Log Gamma shows an HDR look at about 300 nits. Practical use he gives: if you cannot tell whether a light just outside the door will be visible, flip to HLG; in his example the SDR view bloomed while the HLG view looked contrastier and underexposed, and it took a whole stop more to get the HDR look he wanted, which then clipped the SDR version. If a light must be painted out, decide on the spot, tell the script supervisor, and add a "V" to the slate. Context he gives: on a Netflix title, deliverables were required in both SDR and HDR, with HDR graded first and SDR derived by the colorist.

**Hot buttons he programs (workflow).**
- F1 = Lum Coloring (false color, his nickname "Predator mode"). Advantage over other brands: you can choose which grey sits where. On a green screen, a consistent grey across the screen means even lighting and correct exposure.
- F2 = waveform scopes window; F3 = left open (second scope layout).
- F4 = DIT 3D LUT on/off (to compare LUT and raw).
- F5 = picture-and-picture (side-by-side), useful with four cameras.
- F6 = Fast Mode, which cuts monitor latency (he cites even about 8/10 of a second of lag as enough to ruin a focus pull or iris/lighting cue). Trade-off: in Fast Mode you can't use false color, scopes or other functions at the same time.

**Practical set habits.**
- Velcro tabs on the monitor frame naming the actor (first name, not character) and the camera, so in a multi-cam PAP view you know who is on which image.
- Tabs for the ND and filters in use. Reasoning: if the focus puller struggles and he sees an ND 6 on, he knows pulling it gives two more stops of depth-of-field to work with. (ND .3 = 1 stop; ND 6 = 20 stops in density, so this is presumably ND 0.6 = 2 stops; the text says "ND 6 ... two more stops", treat the number as garbled and the "two stops" as the meaning.)
- Gorilla Glass protector now fitted from the factory; keep monitors in shade with some ventilation or a small fan since they struggle in heat; check SDI ports are fully seated before powering up.

**Mistakes / what he'd do differently.** Don't trust an uncalibrated monitor outside; don't leave Fast Mode on if you need scopes.

**Source.** [Flanders Monitor Setup & Calibration]

---

## 3. Colour shifts when you stack ND: IR pollution

**Situation.** Shooting bright exteriors with heavy ND on a digital cinema camera; blacks and greens go red/brown/magenta, or skin looks drained.

**What he does and why.**
- Cause: sensors respond beyond visible light into infrared; ordinary ND filters block visible light but let IR through, so the extra IR reads as red-biased data and shifts the picture as ND density rises. Film was not as sensitive; Canon/Sony style cameras with IR-cut OLPF don't show it much.
- Two Tiffen fixes tested on a RED Dragon: (a) Hot Mirror IRND reflects IR; but as density rises it drains skin tones ("drains the life from the face" in his words). (b) Water White IRND (dye based) adds green to compensate the red shift; he finds IRND 1.5 and 1.8 the sweet spot on that camera.
- Where each camera starts to need IR filtration (density of the ND, 0.3 = 1 stop): Blackmagic about 0.6; RED Dragon about 0.9; ARRI Alexa about 1.2 (greens start going brown); Canon C500 performed well without IRND because of its IR-cut OLPF. The RED Epic with the older sensor was tested against the C500 too (no numbers in the text).
- Rule: account for the shift when stacking, because you can add too much green or too much polarisation on skin. Results differ per camera, so test the exact filter and camera before the job.

**Numbers in context.** ND values are optical density: 0.3 = 1 stop, 0.6 = 2, 0.9 = 3, 1.2 = 4, 1.5 = 5, 1.8 = 6. The tests compared straight ND .3 with straight ND 2.1 and IRND 1.5/1.8 with Hot Mirror 1.5, graded back to match the ND .3 frame.

**Mistakes.** Putting a straight ND of 1.8 or more on a Dragon/Alexa/Blackmagic and fixing the colour only in the grade; assuming a Canon test result applies to your RED.

**Source.** [IR Pollution: How to Combat It]

---

## 4. Camera assistant focus monitor setup and remote follow focus

**Situation.** A 1st AC (Derek Edwards) building a focus monitor and calibrating a remote focus system; the DP wants to understand what the AC needs.

**What he teaches and why.**
- Focus assist colour: green is easier on the eyes than red, which "bleeds" on the SmallHD DP7. Choose a colour that is not common in the scene (green peaking is bad in a field of greenery); then B&W monitor mode is better for focusing because contrast is easier to read and colour confusion disappears.
- Sensitivity: at maximum, almost everything lights up and you can't tell what is sharp; for talking heads turn it down so only the true plane shows. If the actors move a lot, turn it up. He used about 7 on the DP7 on a feature (The Babysitter).
- Three planes of attention on a face: ears, eyes, nose; the critical point of focus is the eye unless told otherwise.
- Focus is storytelling: it directs the audience's eye; a missed pull can ruin a scene. Learn how each lens breathes. Use peaking, assist and pixel zoom after testing the settings.
- Hardware: size of the monitor matters (too big or too small both strain); keep the focus tree light enough that one person can move it.

**ARRI WCU-4 (remote focus) calibration flow.** Menu, Lens Data, Lens Programming, Create Lens File; motors calibrate (they "dance"); choose lens brand; give a nickname; choose focal length (list goes up to 300mm); enter serial number; choose imperial or metric. Then calibrate distances on the handset: infinity, then 2 ft, 2.3, 2.6, 2.9, 3, 3.3 and so on (take the next closest mark if a value isn't offered), tap Finish, Save. Then put tape marks on the handset ring with the marking disc (e.g. 10 ft, 5 ft, 4 ft). With a smart lens the camera, motor and hand unit share data: the stop (T2 shown on handset), lens identity, and you can add an iris motor, depth of field readouts; the handset must be recalibrated every time it is powered off (the motor runs a countdown). The system can also pass lens/stop info to monitors so director and DP see it.

**Source.** [How to Set Up Your Focus Monitor], [01 How to Calibrate ARRI WCU-4p]

---

## 5. Choosing a light that is easy to set and punchy: SkyPanel S60-C and 2K open face

**SkyPanel S60-C (LED).** Use it when you need quick colour control and a soft key. Features he lists: CCT from 2800K to 10,000K, plus/minus green, hue and saturation, RGBW mixing, source matching and built-in digital gels (replaces carrying 3 gel types); fast response to dimmer cues and DMX; at least twice as bright as the Kino Flo Selects; true soft quality with a mixing chamber, about 2000 calibrated LEDs, soft shadows with no multiple edges or colour fringes; consistent colour and intensity across the field; large surface wraps like a beauty light; usable for greenscreen wash by dialing the green. He calls it the LED to choose when using LED as the key source.

**2000W Arrilite open face.** Same faceted reflector as the 750W; very punchy, designed to bounce or pass through diffusion; comparable output to an older 5K Fresnel (his claim) at a small draw. Uses: a "workhorse" like a 1K baby; punching light into rooms so they look lived-in from outside; creating realistic daylight rakes inside or outside; when you need punch but low profile.

**Source.** [LED ARRI S60-C SkyPanel], [2000 Watt OPEN FACE Arrilite]

---

## 6. Topics the batch raises but whose answers are only in the audio (no text available)

These are question prompts from Shane's podcast; they show what DPs ask, but the PDFs contain no answers, so treat as a reading list, not guidance.
- Camera tests (Ep 9, 28): how to isolate lens vs sensor vs compression; test extremes of under/overexposure and colour quality; Varicam 35 vs Red; Ursa Mini.
- Shutter and frame rate (Ep 8, 9, 35, 44): 23.98 vs 24 vs 30 and the film look; shutter angle vs shutter speed; European/US mains frequency and flicker; judder.
- Exposure and log (Ep 12): skin tone exposure when shooting log; over- or underexpose; false color and 3D LUT basics; Red Dragon rated 250 ASA (a listener's practice, not Shane's).
- IRE for faces (Ep 8): a listener quotes Shane as exposing faces at 60 to 70 IRE; contrast this with the false color lesson above where 45 to 55 is the one-stop-over figure.
- Photometrics and big sources (Ep 34, 35, 37, 45): choosing 6K/12K/18K for a window shaft; math for a fixture vs sun and with a bounce.
- Metering (Ep 34): the Sekonic L-478DR vs L-758 Cine question.
- High speed (Ep 50): about six times the normal light at very high frame rates; flicker-free HMI ballasts vs LED.
- Filtration (Ep 49) and lenses (Ep 22, 49, SIC 13): anamorphic, Canon CN-E vs Cooke S4, Rokinon, compression ratio on RED for green screen.
- Monitoring (SIC 13): whether a SmallHD OLED can serve as a reference when there is no DIT.

---

## Checklists & rules of thumb

Exposure and false color
- Meter first, then confirm with false color; set the false color band so skin is the grey, then judge everything else against it.
- Starting IRE targets from him (RED Dragon): high-ish key face about 45 to 55 (about one stop over); day exterior 50 to 60 or 45 to 55; low-key bar or darkened room 15 to 25 (with window ambience up to 25 to 40); moonlight 15 to 20.
- Backlight about half to one stop under key and grey on the hair, not orange.
- Drop distracting windows/practicals with dimmers (he used 70% and 55%/70%) rather than letting them clip.
- Keep false-color black level around 3 to 5 to see where shadow detail ends.
- Fill example: two stops below lens setting for the lit setup; five stops down in the dim bar setup.
- Removing diffusion or moving the key closer lifts the face roughly 10 to 15 IRE (45 to 55 became 60 to 70).

Monitoring and LUTs
- Rec. 709, gamma 2.4, 6500K, SDI Video, calibrate on location with a probe about every few months or after big temperature swings.
- Bake CDL variants (cool/neutral/warm overcast) into the show LUT and load them in the monitor (16 slots on the DM220/160).
- Use an HDR simulation (HLG) to decide whether an off-frame light needs VFX paint-out, and mark "V" on the slate.
- Program hot buttons (false color, scopes, LUT toggle, PAP, Fast Mode) and label monitor tabs with actor and camera names, and ND/filter in use.
- Fast Mode kills simultaneous false color/scopes: use only for focus, iris and lighting-cue work.

ND, IR and camera systems
- ND density to stops: 0.3 = 1, 0.6 = 2, 0.9 = 3, 1.2 = 4, 1.5 = 5, 1.8 = 6.
- Start worrying about IR at: Blackmagic about 0.6, RED Dragon about 0.9, Alexa about 1.2; Canon C500 is fine without IRND.
- IRND 1.5/1.8 was best on the Dragon; Hot Mirror kills skin life at high density. Always test your own camera and filter pair.

Focus and assistant kit
- Green peaking, B&W monitor, sensitivity low for static dialogue and high for movement; critical focus on the eye.
- Make the focus tree one-person portable; calibrate the lens file (infinity, then close marks) every power-up with the WCU-4.

Light selection
- Need quick colour changes, DMX cues, soft key: SkyPanel S60-C (2800K to 10,000K, plus/minus green).
- Need punchy bounce or daylight rake in a small package: 2K open-face Arrilite.
