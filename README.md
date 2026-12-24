# Yoshi Camera

**One shutter. Every camera.**

Live at **[yoshicamera.com](https://yoshicamera.com)** — open it on a phone.

Yoshi Camera is a browser camera app built around a single idea: instead of
picking a filter from a menu, you swipe through a rack of entirely different
*cameras*, each one a from-scratch image algorithm rather than a colour
preset laid over the same feed. Some ration colour like a fixed budget. Some
draw with typography instead of pixels. Some remember the last few seconds
and paint with time itself. None of them use a model — everything on screen
is arithmetic over the live frame, computed in your browser, every frame.

A project by [Yoshi Babaganoush](https://x.com/minted_i).

---

## The cameras

Try all 51 cameras on the sample portrait before giving the browser camera
access. Choose **Open camera** for a live view, or **Import** for a photo
or video. **Adjust** opens the controls beneath or beside the picture.
The viewfinder keeps its framing and brightness. Use **Look** for effect
controls, **Source** for the lens and sound, **Export** for file options
and **Info** for instructions, links and preview storage. Press the small
white shutter to take a photo while adjusting. **Done** returns to the strip.

| Camera | What it does |
|---|---|
| Gamut | Every colour, once |
| [Nest](https://yoshicamera.com/#nest) | A photo made of itself |
| [Noon](https://yoshicamera.com/#noon) | Two photos made only of shadow |
| [Stutter](https://yoshicamera.com/#stutter) | Repeat an eye or a smile |
| [Heist](https://yoshicamera.com/#heist) | Rebuild a scene using the pixels of another |
| [Ping](https://yoshicamera.com/#ping) | Watch a wave find its way around colour boundaries |
| [Scrawl](https://yoshicamera.com/#scrawl) | Print a portrait from your own handwriting |
| [Hunt](https://yoshicamera.com/#hunt) | Go looking for the colours to finish a picture |
| [Melt](https://yoshicamera.com/#melt) | Stretch a band of the picture into dripping paint |
| [Rush](https://yoshicamera.com/#rush) | Drag a sharp centre through radial light trails |
| [Mercury](https://yoshicamera.com/#mercury) | Move light across a metallic relief |
| [Rip](https://yoshicamera.com/#rip) | Tear one exposure open to reveal another |
| [Trichrome](https://yoshicamera.com/#trichrome) | Three moments in one colour photograph |
| [Rosette](https://yoshicamera.com/#rosette) | A kaleidoscope you can steer by dragging |
| [Gravity](https://yoshicamera.com/#gravity) | Pull streaks of light through the shadows |
| [Duplex](https://yoshicamera.com/#duplex) | A two-ink halftone print with adjustable registration |
| [Booth](https://yoshicamera.com/#booth) | Four poses on a single contact sheet |
| Ink | A fixed amount of ink |
| Rain | Written in falling glyphs |
| Mosaic | Assembled from emoji |
| Joiner | A composite camera |
| Fold | A weaving camera |
| Facet | A compound eye |
| Ridge | A carbon relief camera |
| Riot | A graphic poster camera |
| Halo | A touch-bent time lens |
| Prism | A colour constellation camera |
| Litho | A living topographic camera |
| Interference | A moiré camera |
| Shatter | A glass camera |
| Infinite | A recursion camera |
| Goober | It has identified a goober |
| One Bit | Two colours, nothing else |
| Ribbon | One line per moment |
| VHS | A magnetic tape camcorder |
| ASCII Deluxe | A high-detail character camera |
| Veil | An ink-band camera |
| Fresco | A painterly glitch camera |
| Afterimage | An accumulated exposure camera |
| Glass | A pane in front of the scene |
| Bitrot | A corrupted-file camera |
| Tide | A flow-field camera |
| Passes | The frame taken apart |
| Portal | A window left standing in the room |
| Stain | Every colour, in one place |
| Impasto | Paint with a thickness to it |
| Wash | Pigment on wet paper |
| Stitch | The present, punched out of the past |
| Loaf | The last few seconds, as a solid |
| Turf | The colours in the room, at war |
| Stack | Any camera, through any other |

Gamut is the founding camera and the one described in detail below; every
other instrument is its own algorithm with its own sliders, living in the
same file.

---

## Finding a camera

- Tap a preview, flick through the strip or drag the ticks below it. A drag
  names each camera as you go and switches when you lift your finger.
- Tap the camera name or **All 51** to search names and descriptions.
  **New** shows the five latest cameras. **Touch** finds cameras you can manipulate directly. **Sound** finds
  the ones that respond to the microphone. Tap the star to pin the current
  camera, then choose **Pinned** to find it again.
- Swipe the picture to switch cameras. It leans with your finger and names
  the next camera. Let go once the name turns green, or drag back to stay.
  A quick flick works too. On cameras that use drags for their
  own effects, flick inwards from the side or use the strip instead.
- Press and hold **Compare** to check the original without changing the mix
  or the recording. Expand the preview to hide the editing controls while
  keeping the shutter and video button available.
- On a phone, pull the title bar of a panel down to put it away.
- In search, press Enter to open the best match.
- On Android, Back closes an open panel in browsers that support it.
- On a keyboard use the left and right arrows to switch cameras, Space
  for a photo when the viewfinder has focus, and Escape to close a panel.

The strip shows a common subject so you can compare different algorithms.
The source is a generated British Shorthair portrait in `assets/studio.webp`.
The previews in `assets/cameras.webp`, `assets/collection.webp`, `assets/oddities.webp`,
`assets/stutter.webp`, `assets/noon.webp`, `assets/nest.webp` and `assets/gestures.webp` are Yoshi Camera renders indexed by camera ID.
The full picker can also show your last frame from each camera.

---

## Oddities

Choose **All 51 → Film packs → Oddities**. Try these seven experiments.

- **Nest** rebuilds your scene from tiny copies of your scene. Tap a tile to
  fall into it: it is the whole picture again, made of tiles again, with no
  bottom. Drag up to sink in by hand and down to climb out. In **Adjust →
  Look**, **Forever** keeps falling and makes an endless video. Lower
  **Tiles across** to make each copy easier to see.
- **Noon** holds two photographs in one sheet of cut paper, with nothing
  printed on it. Drag the sun: morning shadows form one picture, evening
  shadows form the other and midday leaves the page blank. Tap **Keep
  morning** and point somewhere else to fill the second half. In **Adjust →
  Look**, **A day** moves the sun for you and **Clock** uses the real time.
- **Stutter** cuts a single frame into a collage. Try a close portrait.
  It looks for two dark details and a bright gap between them. Tap or drag
  to pick the detail yourself. Use **Cut size** to change the scale,
  **Repeats** to change the length of the run and **Slip** to stagger the
  strips. Choose **Rows** or **Columns** for a single direction. **Reset**
  restores automatic placement and the original layout.
- **Heist** lets you steal a sunset and spend its pixels on a portrait.
  Tap **Steal pixels**, then point at a new scene or import a second photo.
  Drag sideways to circulate the colours. At full Mix each pixel of the
  fitted donor grid goes to exactly one position. The first exposure is
  held at up to 1.4 MP (0.5 MP on low-memory phones), then fitted to the
  print. Signature and file damage alter the result.
- **Ping** treats colour boundaries as obstacles. Tap between buildings or
  drag the origin from one eye to the other. Vary Resistance and Frequency
  under **Adjust → Look**. The waves are simulated from the picture.
- **Scrawl** turns your doodle into a printing stamp. Try a loose spiral.
  Add another stroke, undo it with the curved arrow or tap **Clear ink**.
- **Hunt** turns a picture into a scavenger hunt. Tap **Set target** and
  aim the small lens at colours around you. Drag it over an imported photo
  to play indoors. A matching patch fills each dot and a closer match can
  replace it. Tap **Lock** to stop collecting. The white shutter saves
  even a partly filled mosaic. Hunt runs on its own, outside Stack.

Switching cameras clears the banked donor, strokes and mosaic.

## Shooting with buttons

In **Adjust → Source**, choose **Phone camera** to request the system camera.
If it offers a volume shutter, take a picture with it and accept the shot.
Yoshi applies your current effect to the returned photo. Use the white
shutter to export. Some browsers open a file picker instead.

**Button shutter** is off by default. Turn it on and close settings to try
a keyboard-style remote that sends Enter, a camera key or a volume key.
The website only receives keys the operating system and browser forward.
The setting resets on reload. Space also works with the viewfinder focused.

## Four cameras to steer by touch

Choose **All 51 → Touch**. In **Melt**, drag across a bright edge to pull
its colour down the picture. Change direction in **Adjust → Look**.
In **Rush**, put the sharp centre over an eye or a light. In **Mercury**,
drag the light across the scene and try Oil, Gold and Silver.

In **Rip**, tap **Freeze print** and move your subject, or import another
photo. Drag the torn opening to reveal the second shot inside the first.
The white shutter saves the collage. Reset or switching cameras clears the
print. In Stack the effect uses a single live source.

## Taking several exposures

Try **Trichrome** with a stationary phone and Split at zero. Tap **Lock red**,
move your subject, tap **Lock green**, move again and tap **Lock blue**.
The background stays in colour and the moving subject splits into ghosts.
In **Booth**, tap **Pose** four times to fill a contact sheet. You can also
import a different photo for each exposure.

The curved arrow undoes the last exposure. The white shutter saves the
composition at any point, including any parts that are still live. Start over,
Reset or switching to another camera clears the exposures.

## Darkroom

Tap **Lab** to try 12 looks on the same frame. Choose one and tap **Use**,
or tap **Stack two** and pick a pair in order. The result opens on the full
frame for adjustment. **Save sheet** downloads a 1200 × 1760 PNG of the
square proofs. The sheet is a preview. Use the white shutter for a still.

After a shot, **Lab → Roll** shows recent standard PNG prints. Open one,
tap **1:1** and pan to inspect detail. **Original** switches to the imported
file or the lens file when available, including any embedded metadata.
**Try 12 looks** uses the viewfinder crop of a lens shot. Held frames,
time-based effects and some special captures can be print-only. HDR and
file-damage exports, GIFs and recordings bypass the roll.

This roll lasts until reload or tab closure. It holds up to 12 prints and
drops older ones as their files use up the device budget. **Clear roll**
removes these copies. Downloads stay on your device.

## Quick controls and film packs

Drag a knurled wheel to make a relative adjustment. Tap the name above the
right wheel to cycle through controls. Double-tap a wheel to reset its value.
The sliders in **Adjust** still provide the full controls.

Open **All 51 → Film packs**. Pick Oddities, Chroma, Press, Physics, Time, Chaos or
Lucky to limit the strip, swipes and arrow keys to a smaller selection. Lucky
draws five different cameras each time. Tap the pack name to change it or
return to all 51.

## What else it does

- **Camera links.** In **Adjust → Info**, choose **Copy camera link** to share a
  camera by name. The link leaves out your photos and settings.

- **Instant print.** A dated print feeds out and develops, then clears the
  finder after about a second. If the file needs longer, a small **Saving**
  light stays in the slot. The paper and date only appear on screen.
  Quick saves skip the reveal. Reduced motion keeps the print still.
- **Stills and video.** The shutter saves a PNG. Recording saves MP4 where
  the browser supports it, falling back to WebM otherwise — pick a fixed
  aspect (Reel 9:16, Square 1:1, Wide 16:9, or full Screen) before you start.
- **GIF.** Hold the shutter to record a short loop instead of a still.
- **Share sheet.** Saves go to your downloads, which on a phone is not the
  camera roll — the picture is on the device but nothing that shows
  photographs will show it. Turning on `Share sheet` hands the finished file
  to the system sheet instead, so Photos, Drive, Messages and the rest
  appear as destinations and the picture can land in your gallery. It's off
  unless you ask for it: a shutter press should take a photograph, not open
  a conversation about where to send it. Stills, GIFs, clips and every
  export mode go the same way. The sheet needs the shutter press still to be
  live, so a slow full-resolution develop falls back to a download and says
  so.
- **Dice.** `Dice` on the quick panel (or `Roll the dice` in **Adjust**) rolls every control on the current camera at once. Sliders land
  on a triangle centred on the middle of their range, so a roll is usually
  somewhere interesting and only sometimes at an extreme; every control in
  the rack has been driven to both ends without breaking. **Undo** restores the
  settings from just before your last roll. `Reset` puts
  the camera back.
- **Pinned cameras.** Hold a tile in the launcher to pin it; pinned
  cameras come first, in the order you pinned them. The rail keeps the
  rack's own order, because a scrub needs the same camera under the same
  spot of the finger every time.
- **Cameras that listen.** With `Sound` on, Turf, Rain and Bitrot hear the
  room: noise raises Turf's fury, pours more Rain, and damages Bitrot's
  file further. The level is relative to the room — a slow floor follows
  its hum and a slowly falling peak its loudest moments — so a quiet room
  and a loud one both use the whole range. `Reacts to sound` in **Adjust → Source** turns it off without turning off the recorded sound.
- **It remembers.** The last camera, each camera’s Mix, every setting you moved and
  the launcher's last frames come back next time — kept in the browser's
  own storage on the phone, and nowhere else. Only settings that differ
  from a camera's default are kept, so an improved default still reaches
  anyone who never touched it.
- **Framing.** Imported files fit in the viewfinder at their original
  proportions. Controls sit underneath in portrait and alongside on wide screens.
- **Signature.** `Signature` stamps YOSHI CAMERA into the corner of stills,
  GIFs and clips. It's off unless you turn it on, and every export goes
  through the one function that draws it, so there's nowhere else it can come
  back from.
- **Live photo quality.** On supported cameras, Yoshi asks for the largest
  reported still up to 32 MP and retries with the device defaults if needed.
  If that fails, times out or changes the framing, Yoshi keeps the video
  frame from the shutter tap. The preferred stream width is 1920 pixels,
  2560 without a still API or 1600 on low-memory phones. The browser and
  camera choose the actual stream. The export keeps the viewfinder crop.
  Standard single-frame exports have processing budgets of 3.2 to 8.5 MP on phones
  and up to 12 MP on desktop. **Adjust → Export → Studio quality** raises
  those limits to 8 or 12 MP on supported phones and 16.6 MP on desktop.
  It reopens imported photos from the original file. This switch lasts for
  the session and is disabled on low-memory devices. A smaller source, the
  selected crop and individual effects can all limit the result.
  Cameras that depend on motion, and Hold, save the rendered moment.
- **Extra white.** Exports a still as an Ultra HDR JPEG — an ordinary SDR
  image with a gain map appended, so HDR screens can drive the highlights
  past white. A mask overlay (`Show mask`) previews which pixels will burn.
- **Rot the file.** Saves the still as a genuinely damaged JPEG instead of
  a clean PNG — the corruption is in the file's own bytes, not painted into
  the picture, so every viewer that opens it decodes its own version of the
  wreckage and re-saving cannot undo it. Works from any camera. Only the
  entropy-coded scan is touched and never with a byte that could pass for a
  marker, so the file still opens; because a browser-encoded JPEG carries no
  restart markers, one damaged value runs to the bottom of the frame, which
  is exactly why the damage falls in long bands. Mutually exclusive with
  Extra white, whose gain map lives in the same bytes.
- **A photo or video instead of a lens.** `Use a photo or video` runs every
  camera on a picture or clip you load, drag in, or paste, instead of the
  live feed — no camera needed. A loaded video loops continuously as the
  source, so effects that read motion work on it the same way they do on
  a live feed, and recording from it carries the clip's own audio through
  to the export, not just the mic.
- **Zoom, torch and focus.** Where the browser exposes them (Chrome on
  Android), lens controls appear on the picture itself and in **Adjust → Source**. iOS hands out none of these, by Apple's own design.
- **Hold.** Freeze a frame, then tap the shutter to save exactly that
  preview. Tap **Held** to resume.
- **Installable, and works offline.** It's a PWA — add it to your home
  screen and a service worker caches the app shell for tunnels, flights, and
  patchy signal.

---

## How it works

Four steps for Gamut, no machine learning anywhere:

1. The camera frame is scaled down to a grid.
2. Every pixel is ranked by where its colour falls along a **3D Hilbert
   curve** through the RGB cube.
3. Those ranks are sorted.
4. Rank *n* receives palette colour *n*.

In **Adjust → Look**, choose **Classic** (the default) for the original full RGB cube,
**Vivid** for richer colours, or **Electric** for the
strongest separation. The latter two sample small cubes near the outer
faces of the RGB cube, in Hilbert order. Electric also includes colours
with a large gap between their brightest and darkest channels. For very
large imports the selection widens to fit every pixel.

Each camera remembers its own **Mix**. Lowering it on one camera leaves the
others at full strength unless you change them too. For Gamut, keep it at 100% for pure palette colours.
Lower it to bring the original photo back. The previous Fidelity setting
is preserved as the inverse of Mix. **Smoothness** groups neighbouring
colours before sorting while preserving high-contrast edges. The default
uses no extra dither. **Preview grid** controls the live texture without
lowering still resolution, even when you roll the dice.

In **Gamut → Adjust → Look → View → Plate**, the shutter saves a square
4096 × 4096 Hilbert plate using all 16,777,216 RGB colours. Use plain PNG
with Signature, Extra white and Rot the file off for exact colours.
Camera view uses one distinct colour per pixel at full Mix. Full-size
sorts run in a local worker where supported.

Stain runs that same sort over part of a frame instead of all of it. Whatever
the selection comes to, the palette is built to exactly that many colours and
each is spent once — so a small stain gets coarser steps between neighbours,
never fewer colours to pick from. The selection itself is decided at grid size
and scaled up, which is what lets the shutter develop at full resolution
without changing what you chose.

Portal is the one that reaches outside the frame. A rectangle is given a
direction and a distance, and the gyroscope's orientation — a quaternion off
`deviceorientation`, swung round to look out of the back of the phone — is all
that is needed to project its four corners onto the screen. So it stays where
it was left as you turn, and narrows to an edge as you come alongside it,
without any world tracking, any SLAM, or any SDK. What it cannot know is where
you are standing: turning works, walking does not, which is why it is a window
and not a doorway.

Impasto is the one that paints rather than filters, and it does two things
no other camera here does. It keeps a **height** alongside the colour — every
stroke deposits into it, and a lighting pass at the end turns that height into
surface normals and rakes a light across them. That is the whole difference
between a picture of a painting and a smear filter: ridges catch the light and
furrows hold shadow, so a brush that was loaded reads as loaded.

And it **paints by disagreement**. Each frame it measures how far the canvas is
from what the lens sees and lays the next strokes where the gap is worst, which
is the old painterly-rendering trick and exactly right for a camera: hold still
and the error falls until more strokes stop improving it, at which point the
brush is put down and nothing is painted at all. Move, and the error climbs and
it picks the brush back up. Nothing is ever wiped — wet strokes go down over
dry ones — so the canvas is a record of everything it has seen since you last
tapped it.

Wash is the opposite of Impasto in every respect, which is what watercolour
is. Nothing sits on top: each layer is transparent, so pigment multiplies the
paper rather than covering it and the white of the paper is the only light in
the picture — every unit of density is one more glaze, and the picture can only
darken as pigment is added. The tone is laid in a few flat washes with the hue
kept and the saturation lifted, because pigment out of a pan is stronger than
the thing it depicts. The detail that gives the medium away is the **wash
edge**: as a wash dries, pigment is carried to its boundary and stranded there,
so every shape is outlined in a darker version of itself. Each pixel counts how
many of its neighbours belong to a different wash, and that count is the rim.
Edges are crooked because the picture is sampled through a warp before it is
quantised, rather than being drawn cleanly and roughened afterwards.

Both edges — the rim and the ink line — are continuous quantities rather than
per-pixel tests, which is what keeps them from arriving on screen as
staircases. The rim compares the wash coordinate against a blurred copy of
itself, so it varies smoothly and widens where the tone turns slowly, exactly
as a real one does. The line is a full Sobel, so it has no preferred
direction, and it is bled and then pulled back in: a soft edge on something
that is still a line.

Impasto has a second implementation of itself on the GPU, in WebGL2, which
runs where there is a real graphics card underneath. Dabs become instanced
quads blended into two targets — colour over what is there, height added to it
— and the lighting becomes one full-screen pass, so the paint can live at twice
the size of the screen rather than a quarter of it. The CPU keeps the part that
is a decision rather than arithmetic: a small error map comes back from the GPU
each frame, coarse on purpose, and the next strokes are aimed with it.

WebGL2 rather than WebGPU deliberately: nothing here needs a compute shader,
and WebGL2 runs on essentially every phone that can open the site. It refuses
to start on a software rasteriser — Chrome falls back to one on machines whose
drivers it will not trust, and there every fragment costs more than the
JavaScript it replaced — and it times its own first twenty frames, standing
down for the session if it is not comfortably inside the frame budget. The
picture is the same either way.

Stitch is a port of the punched-photograph studio in
[jamescamera/dots](https://github.com/jamescamera/dots), where a photograph is
cut into discs and stitched into a second picture. Live, the material is not
only finite but older than the picture being made from it: a plate is taken —
one frame, held — and every disc placed in the live picture was cut from
somewhere in that older frame. Hold still and the plate agrees with the world,
so the picture comes back clean. Move, and the past stops holding what the
present is asking for; the colour that has run out is replaced by the nearest
one the plate still has, and the picture goes wrong in a way that is a record
of what changed.

The supply arithmetic is the studio's: colour binned five ways a channel, a bin
that cannot serve a demand passing it to the nearest bin that can. What matters
is that capacity is measured in *discs*, not pixels — a punch takes the area
under the die with it, so what a colour can supply is how many holes of that
size fit inside it. Without that there is no scarcity and no camera: four
hundred discs against four thousand loose pixels never runs out of anything.

The studio's skin mask and face box were deliberately left behind. They are
heuristics rather than a model, but the claim above — that nothing in here does
face detection — is worth more than the crop they would have given.

Loaf stops throwing the last few seconds away and draws what they add up
to: a solid with width, height and time as its third axis, standing in the
room and turning. The face towards you is the present; the faces down its
sides are one row or one column of the frame, one per moment, laid edge to
edge, so whatever moved leaves a streak running back through the block and
whatever stood still leaves a straight grain.

It is built by stacking the frames themselves rather than by assembling its
six faces separately, which is what keeps it a 2D-canvas camera at all. A
slice is a flat rectangle at a fixed depth, so under projection it lands as
a parallelogram — an exactly affine map, which `setTransform` draws with no
approximation. The side faces then come out for free: each slice hides all
but a thin strip of the one behind it, and those strips stacked up *are* the
row-per-moment picture, sampled a little wide. That is why raising Slices
sharpens the sides of the block and not its front. The eight corners the
wireframe is drawn through are taken from the same affine maps rather than
projected separately, so the box cannot drift off the picture inside it.

Every slice is a quad the size of the whole block, so painting sixty of them
at screen resolution means filling the screen sixty times over — four frames
a second on a machine that runs the other cameras at fifty. The volume is
therefore built in a buffer well under screen size and drawn up afterwards,
which costs nothing that was ever there, because the slices being stacked
are only a couple of hundred pixels across to begin with. The two things
that genuinely are sharp — the front face, which is drawn straight from the
live feed rather than from a stored copy of it, and the wireframe — are
drawn onto the screen itself, after.

Sweep is the one control that means the same thing in every mode: how far
back through the block you are looking. It runs a knife through the stack so
the exposed face is a frame from that many seconds ago, and you can cycle
right back through the block a moment at a time. What the knife takes off is
not thrown away, only ghosted — otherwise the moment you are on floats in an
empty wireframe with no sense of how much block used to be in front of it.
Set Block to **Pick** and it stops cutting and starts choosing — the whole
block goes to glass and one frame inside it lights up, hanging in the ghost
of every other moment — and the shutter then hands you that frame, flat,
rather than a photograph of the box it came out of.

How much a volume is worth is not obvious arithmetic, and getting it wrong
is what kept this from looking like the thing it is a picture of. Every mode
that reads as a volume rather than a surface — Glass, and the ghost Pick
hangs its chosen moment inside — divides its per-slice alpha by the slice
count, so Density means the same thing whether the block is built from
sixteen frames or seventy. That division is the natural thing to do and on
its own it is wrong: it assumes every slice covers every pixel, when a block
seen at an angle has its slices offset across the screen and most pixels are
crossed by only a fraction of them. It thinned the volume about fourfold —
the ghost measured at luminance 40 against a scene of 195, where the
arithmetic said 120 — so the block could only ever come out as an opaque
brick or a wash with nothing legible inside it, and never the thing it is
supposed to be: something you can see into. The correction is a measured
constant rather than a derived one. With it the default ghost sits at 105
against that same scene, with Density spanning 25 to 128.

Glass gets a near face for the same reason. A volume with nothing sharp
anywhere in it reads as fog rather than as something you are looking into,
so its nearest slice is drawn from the feed like every other near face, but
at an alpha you can see through: the present is legible and the trails
behind it still come through, which is the whole point of the mode.

The ghost is drawn at every other slice, each thickened to stand for the
pair — it is a smooth accumulation, so nothing in it survives one slice to
the next the way a lit face does, and halving the draws is invisible while
handing back what showing the cut-away part cost. It arrives at the size the block kept it, which is
smaller than a photograph and cannot honestly be anything else: the past is
only as big as what was stored of it, and scaling it up afterwards would be
inventing detail rather than recovering any. The stored frames are sized to
spend the whole memory budget for exactly this reason.

Carve turns the block inside out: it rubs out whatever did not change from
one moment to the next, which empties the room out of the solid and leaves
only the things that moved, hanging in it as worms. What survives is not one
slice of the still room but all of them stacked, so the per-slice
transparency is solved for rather than set directly — otherwise the slider
does nothing at all until its last few percent. A frame picked out of a
carved block comes away as a cut-out of just what was moving at that
instant.

Turf is after a small shader on [smoothstep.io](https://smoothstep.io) in
which a grid of creature types fights itself: every cell picks a neighbour,
and the one opposite it, at random, and takes the type of either that beats
it. The type chart does all the drawing. Here the types are read off the
picture rather than invented: each cell's colour is sorted by hue into a few
**factions**, and the chart is the colour wheel itself — a faction beats the
ones just ahead of it round the wheel and loses to the ones just behind, so
no faction is strongest and the war never settles. Shadows and highlights
have no hue to fight with, so they are two sides of their own that either
stand as walls or get taken by everyone. They started as one grey, and a
black ball on a white wall came out as a single flat patch.

Each side's colour is then lit the way the room is lit at that cell. Drawn
flat, a side kept only the outline of a shape and threw away everything
inside it; relit, the war reads as a map laid over a scene that keeps its
form, and a colour that invades takes on the light of the ground it took.
The neutral thresholds are kept low for the same reason: the dark side of a
red ball is still red, and handing it to the shadows cut every lit object in
half.

Left alone, that forgets the room within a couple of seconds. Topping cells
back up from the camera at random didn't fix it: a lone cell put back in the
middle of occupied ground is eaten the next round, so the scene came back as
static rather than as territory. What works is **home ground**. A cell still
held by the colour the camera sees there is harder to take, and a neighbour
flying that colour takes it back whatever the chart says. Lost ground is
then recovered as a front, the same way it was lost. Hold trades the two
off, and its middle is the tipping point: below it an invasion gains ground,
above it the room pushes the invasion back out, and in between the fronts
wander. Anything that moves repaints the cells it crosses, and a finger
dragged across the picture picks up the colour it lands on and carries it
into enemy ground.

Stack is what the two stacked prototypes, Ink → VHS and Mosaic → Rain,
were testing for. One camera runs on the lens and its finished picture is
handed to a second camera as though it were the lens. Both are chosen from
**Adjust**, and a switch shows either camera's controls — its own
settings, shared with that camera on its own rather than copied. Dice rolls
the pair as well as the settings, which is the quickest way through the
2,162 combinations. A WebGL camera can go first but not second,
because the second stage draws on the ordinary canvas the shutter saves.

The other 48 cameras each implement their own transform the same way —
hand-written canvas/WebGL code reading the raw frame — rather than sharing
one filter pipeline with different parameters.

### Why flat surfaces explode into colour, in Gamut

Because the palette has no duplicates to give them. A blank wall wants to be
one colour, but there is only one of each colour and they've all been
spoken for. So the wall gets a spread of neighbouring shades instead, and
erupts into iridescence — while your face, which occupies a wide range of
colours already, keeps its structure.

### Recording, on Android specifically

Chrome's `MediaRecorder` writes MP4 when a device supports it, and its MP4
muxer records the real duration correctly. Where MP4 encoding isn't
available it falls back to WebM — but Chrome streams a WebM's header out
before it knows how long the recording will run, leaving a "duration
unknown" placeholder baked into the file. Left alone, that makes clips look
far shorter than they are to anything reading the file afterwards (gallery
apps, editors, share targets), and can stop them being trimmed past the
apparent end. Before saving a WebM, this app patches the reserved duration
field in the file's own header with the real elapsed time, so the exported
clip reports correctly everywhere it's opened.

---

## Questions people keep asking

**Is there depth estimation or segmentation in here?**

No. No depth pass, no segmentation, no face detection, no model of any kind,
in any of the 51 cameras. Stain looks like segmentation and isn't: your finger
does the choosing, and the camera only works out what "like that" means —
the same colour, the same brightness, whatever is moving, or simply here. A
tap is a perfectly good selection when the person tapping can see the picture,
and it needs no model to be one. Passes draws tracking marks, but they are
corner detection and nothing more — the smaller eigenvalue of the structure tensor
is large wherever the image turns in two directions at once, which is
arithmetic, not recognition. It can tell you there is a corner there; it has
no idea it is an eye. Passes has no depth layer for the same reason: depth
cannot be had from one still frame without a model. In Gamut specifically, surfaces look coherent
because the transform is very nearly a pure function of colour applied
globally — pixels sharing an input colour land about 8× tighter together
than the frame's overall spread, wherever they are in the picture. Real
materials are already tight clusters in colour space, so the sort inherits
that structure for free. Depth reads correctly because the mapping is
monotonic, so shading gradients survive as gradients.

**Does Gamut really use every colour exactly once?**

At 100% **Mix**, a developed Gamut PNG contains one distinct palette
colour per pixel. A 192 × 192 test photo has 36,864 different colours
in each of the three palettes. The RGB cube contains 16,777,216 colours,
so the algorithm selects a subset for smaller images.

The guarantee applies to plain PNG photographs in Camera view.
Blending the original, stamping a signature, holding a preview frame
or using video, HDR or file damage can introduce repeats.

**What does Dither do to the guarantee?**

Dither changes which pixel receives each colour. The palette stays intact.

---

## Running it yourself

The app runs directly from `index.html` and the images under `assets/`.
There is no build step. Keep `sw.js`, `manifest.webmanifest` and the three
icon files alongside it for installation and offline use.

Browsers only hand out camera access on a secure context, so open it over
`https://` or from `localhost` — not a plain `http://` address on your LAN.
Any static file server works, for example:

```
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

For the optional browser smoke test, install Python Playwright and its
Chromium browser, then run `python3 tests/studio.py`,
`python3 tests/darkroom.py`, `python3 tests/oddities.py` and
`python3 tests/feel.py` from the project root.
Set `CHROMIUM_BIN` to use an existing Chromium executable. The tests use a
synthetic video stream to check saved PNG dimensions on a small screen.

---

## Privacy

Processing happens on your device. Camera access starts when you choose
**Open camera**. **Adjust → Source → Stop camera** returns to the sample. Imports
also release the live lens. Exports download locally or go to a destination
you choose through the system share sheet.

Settings, pins and small previews from cameras you have used are stored
locally in your browser. To clear the previews and prevent new ones from
being saved, switch off **Remember previews** in **Adjust → Info**. This leaves
your settings, pins and downloaded files intact.

---

## Block — the same idea, pointed at a market

[yoshicamera.com/block](https://yoshicamera.com/block) is a separate page that
borrows Loaf's renderer and loads a price series into it instead of a camera
feed. Ninety days of hourly prices are folded so that **across** is the hour of
the day, **down** is the day of the week, and **back** is the week — nothing
averaged away, every cell one specific hour of one specific day. If the hour of
the day matters it shows as vertical banding holding all the way back through
the block; if the weekday matters, horizontal banding.

It does not. That is the point of building it: at single-hour resolution the
effect is a fraction of an hour's own swing, so the block is confetti, and
averaging twelve weeks only divides the noise by three and a half. Collapsing
the weekday axis as well leaves ninety readings an hour, which is the only cut
with enough in each bucket to answer the question — and the page leads with the
answer in the form that matters: **1 of 24 hours clears twice its standard
error, where about 1.2 would be expected if the hour meant nothing at all.**
That is what no effect looks like.

Which is useless on its own, because a block of noise and a broken chart look
identical. So one of the subjects is **air temperature** — a daily cycle nobody
disputes. There the banding is unmistakable and holds all the way back through
the solid, and the same line reads **23 of 24 hours**. Switching between the two
is the whole page: it is what lets you trust the confetti.

The block is for spotting, the flat panel is for reading, and there is a table
view because a turning translucent solid is a bad instrument for precise
values. Colour is a diverging blue↔red with a neutral grey midpoint — validated
for colour-vision deficiency at ΔE 19.2, and deliberately not the red/green
that financial charts reach for first.

Prices come from CoinGecko, which is free and needs no API key and sends
`access-control-allow-origin: *`, so a static page can fetch it directly. That
last part is the real constraint: Stooq and Yahoo are free too but send no CORS
header at all, and every equities source either needs a key or cannot be
reached from a browser. Crypto is also the better subject here — it trades
continuously, so the grain is unbroken, where a stock market's nights and
weekends would cut the block into stripes that say nothing about behaviour.

---

## Prior art

[allRGB](https://allrgb.com) is a long-running community built around the
constraint of using each colour exactly once, and Gamut is a real-time
camera built on their idea, not a new one. Its 3D Hilbert curve construction
follows Skilling's algorithm. Neither is claimed here.

---

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE) — free for personal, noncommercial
use: run it, fork it, learn from it, modify it. Commercial use (a hosted
clone, bundling it into a product, anything sold) isn't covered and needs a
separate agreement. The source is public so the privacy claims above can be
checked rather than trusted, regardless. Images and video you make with it
are entirely yours.
