# Frozen style blocks for ten stylised looks

How to use: copy the fenced `style` block of the chosen look into every prompt, unchanged. Write character cards with the look's pattern, freeze them per story, and repeat them in full wherever that role appears. `scripts/prompt_preflight.py` reads the fences below (`style id=...`) and checks that the block appears exactly once in each prompt.

All wording is original to this library. Looks are described by visual qualities only; they do not name or imitate any studio, film, game or mascot.

| # | Look id | One line | Good for |
| --- | --- | --- | --- |
| 1 | classic-ink-light / classic-ink-dark | Pure white or pure black canvas, one line-art figure, bold graphic metaphors | Concepts, psychology, business ideas |
| 2 | modern-pop-studio / modern-pop-story | Bright tech studio with glass UI, or full-colour story worlds, snappy motion | AI tools, products, adventures |
| 3 | cave-comedy | Rough ink, cave-wall texture, hide costumes, broad reactions | Workplace satire, dark comedy, fables |
| 4 | cozy-story | Soft light, everyday places, gentle gestures | Feelings, relationships, growing up |
| 5 | historical-cartoon | Bold outlines, expressive faces, colourful period sets | History, daily life in the past |
| 6 | amber-noir | Amber light, deep shadow, cinematic suspense | Thrillers, what-ifs, modern fables |
| 7 | rubber-hose-1930s | Springy thin-line hero in hand-inked, muted painted sets | Absurd comedy, music-led shorts |
| 8 | pastoral-gouache | Bright hand-painted landscapes, flat-shaded hero, lively wind | Journeys, work stories, everyday adventure |
| 9 | voxel-sandbox | Block-built world, quick runs and jumps, visible mechanisms | Short adventures, puzzles, rescues |
| 10 | paper-stop-motion | Cut-paper puppets in a miniature cardstock diorama | Wordless fables, physical comedy |

---

## 1. Classic Ink

```style id=classic-ink-light
STYLE: Flat two-dimensional line animation on one uniform, pure white canvas with no texture, gradient or depth. Every figure and prop is drawn in clean black outlines of one medium weight. Up to three saturated accent colours appear as flat fills on graphic metaphors only. Motion is crisp and graphic: shapes slide, snap, draw on and transform in the picture plane. Side views and medium-wide framing.
```

```style id=classic-ink-dark
STYLE: Flat two-dimensional line animation on one uniform, pure black canvas with no texture, gradient or depth. Every figure and prop is drawn in clean white outlines of one medium weight. Up to three saturated accent colours appear as flat fills on graphic metaphors only. Motion is crisp and graphic: shapes slide, snap, draw on and transform in the picture plane. Side views and medium-wide framing.
```

Character pattern: "One stick figure with a hollow circular head, no face, no hair, no clothing, a single-line torso, two connected arms and two connected legs of the same line weight, stable proportions. Each limb has one pose at a time."

Shot pattern: concrete first frame with the key prop -> figure acts on it -> a graphic metaphor transforms (a wall becomes a bridge, a knot becomes a road) -> final beat shows one more action with a visible result, then a short hold.

Reject: canvas not pure white/black, gradients or shading, 3D extrusion, faces appearing, extra or disconnected limbs, black lines overlapping black props until they fuse (light theme), random text, more than three accent colours.

## 2. Modern Pop

```style id=modern-pop-studio
STYLE: Clean two-dimensional animation in a bright high-key white studio with a faint light-grey perspective grid on the floor. Floating translucent glass interface panels glow in cyan and electric blue. Characters are simple flat-coloured stick figures with black limbs. Motion is snappy with quick ease-out settles and small overshoots. Crisp edges, no grain.
```

```style id=modern-pop-story
STYLE: Clean two-dimensional animation with full-colour story environments: saturated flat colour areas, soft cinematic lighting, simple depth from overlapping layers. Characters are simple flat-coloured stick figures with black limbs that stay two-dimensional in every shot. Motion is snappy with quick ease-out settles and small overshoots.
```

Character pattern: one signature garment plus colour ("a bright red knit beanie with no pom-pom and a yellow t-shirt, black stick arms and legs, black shorts, simple dot eyes"). Avoid detailed eyes and pupils.

Shot pattern: hook action in the first 2 s, UI panel or world element reacts to the character's gesture, payoff with a clear state change.

Reject: photoreal skin, detailed anime eyes, the garment changing colour or shape, UI with readable gibberish text, 3D-rendered characters.

## 3. Cave Comedy

```style id=cave-comedy
STYLE: Rough hand-drawn two-dimensional cartoon with crude, confident black ink outlines. Characters have white filled round heads with expressive simple eyes, brows and mouths, thin black stick limbs and animal-hide clothing. Scenery is earthy ochre, brown and dusty red rock with cave-wall texture and small warm fires. Broad, readable comic acting. Full-bleed frame edge to edge.
```

Character pattern: role, age range, head shape, hair (tufts, braid, beard), brows, hide garment cut and colour, one prop ("an elder chief with a long grey beard, heavy brows, a spotted hide cape, holding a bone staff").

Shot pattern: premise -> tempting solution escalates (the pile grows, the fire gets bigger) -> ironic reversal or callback. State where each object starts and ends.

Reject: polished cel shading, modern objects not in the plan, characters swapping costumes, white margins or paper edges, text, the satire framed as real prehistory.

## 4. Cozy Storytelling

```style id=cozy-story
STYLE: Soft two-dimensional storybook animation in full-colour everyday settings. Low-saturation painterly backgrounds with gentle light, warm lamps and window glow. Characters have white filled round heads with small dark oval eyes, simple brows and a short curved mouth, slim white torsos with dark outlines and dark stick limbs. Subtle, unhurried gestures. Clear cartoon contours, no harsh pop colours.
```

Character pattern: default anchor above plus hair and one clothing marker per role; keep static design separate from position and prop states.

Shot pattern: one location per clip, one main prop; establish -> small action -> reaction; new narrative segment = new recognisable location or a named time jump.

Reject: harsh saturated vector look, white card borders, background extras that were not planned, stress graphics leaking into calm scenes, props resetting after a cut.

## 5. Historical Cartoon

```style id=historical-cartoon
STYLE: Polished two-dimensional cel-shaded cartoon with thick clean black outlines and colourful painted period settings. Characters have smooth white filled round heads joined to short white necks, simple solid black oval eyes, expressive brows and mouths, slender solid black limbs and compact rounded black palms, dressed in era-appropriate clothing. Warm daylight, clear readable staging.
```

Character pattern: era, role, garment with colours and trims, hair and brows, one period prop ("an Edo-period fisherman in an indigo short jacket with a white rope belt, short black topknot, thick brows, carrying a bamboo basket").

Shot pattern: one readable action with a period prop per shot, starting pose -> use of the prop -> small reaction; period details limited to 3-4 accurate items checked against sources.

Reject: anachronisms, national stereotypes in faces, iris/pupil detail, realistic hands, paper texture, readable signs, blood.

## 6. Amber Noir

```style id=amber-noir
STYLE: Illustrated cinematic animation lit by warm amber practical lights against deep blue-black shadow. Angular contours, restrained cel shading, strong silhouettes and long cast shadows. Characters have compact matte-black round heads on short black necks, small cream-white eye marks and a short line mouth, simplified black hands and limbs. Suspenseful, deliberate camera with slow pushes.
```

Character pattern: garment silhouette and one light-catching accessory (a pale trench coat, a brass lighter), posture habit.

Shot pattern: one main action and reaction per shot; the light source is in the scene (desk lamp, street lamp); reveal beats use shadow before object. Narration is independent; the character does not speak.

Reject: flat even lighting, colourful palettes, mouth flapping, faces gaining features, smoke or haze that hides the action.

## 7. Rubber Hose 1930s

```style id=rubber-hose-1930s
STYLE: An early hand-inked theatrical cartoon look: one thin-line stick hero performing springy, elastic comedy inside finely hand-drawn period background paintings. Confident visible pen contours, inked seams, hinges and worn edges, flat matte paint with sparse brush texture. A subdued palette of dusty sage green, pearl-grey plaster, grey-taupe, pale ivory and tiny faded brick-red accents. Smooth bouncy timing with anticipation, squash and overshoot.
```

Character pattern: "ONE original thin-line stick hero: flat paper-white circular face, two black oval eyes, tiny brows and mouth, exactly two short curved black hair tufts; the head touches a short black neck; neck, spine, arms and legs are one uniform thin black line; small white four-finger cartoon gloves; black shoes."

Shot pattern: walk in with planted steps -> act on one period prop -> the prop misbehaves elastically -> reaction take -> recovery. State grips and releases.

Reject: yellow or filled faces, filled torsos, smooth digital shading, saturated colours, modern objects, gloves changing count, borrowed classic-cartoon mascots.

## 8. Pastoral Gouache

```style id=pastoral-gouache
STYLE: Hand-painted two-dimensional animation with bright gouache-like backgrounds: dry-brush texture in skies, fields and wood, clear blocks of colour, directional hard-edged shadows and deep space from foreground, middle ground and distant hills. Characters are flat-coloured with clean ink lines. Lively secondary motion in wind, cloth, water and leaves. Sunlit, fresh and hopeful mood.
```

Character pattern: "a hand-inked stick hero with a plain ivory circle head, two tiny black dot eyes, one short mouth stroke and blank cheeks; the torso is one thin ink stroke the same weight as the limbs, touching the underside of the head; arms branch from one shoulder point; legs from a visible Y-shaped hip" plus one costume marker (a red neckerchief, a satchel).

Shot pattern: environment acts first (wind lifts the letter) -> the hero responds -> contact -> result with secondary motion; continuation clips start from an approved end frame.

Reject: the stick body thickening into a full human figure, blush or extra facial features, plastic 3D look, a grey-green haze flattening the scene, white borders. Do not name or imitate any specific studio's films or characters.

## 9. Voxel Sandbox

```style id=voxel-sandbox
STYLE: A block-built game-like world made of crisp cubic voxels with clean pixel-sharp textures on every block face: grass, dirt, stone, planks, water. Bright daylight, clear shadows, readable depth. Quick, purposeful movement: runs, jumps and landings with definite footfalls. Mechanisms (levers, bridges, rails) move visibly and mechanically.
```

Character pattern: "one small stick figure with a matte solid white cube head, two short black hair tufts and two flat black square eyes on the front face, no nose or mouth; torso one thin black square-section rod; arms and legs thin black rods."

Shot pattern: two action blocks per 15 s clip: approach and land beside a fixed landmark -> operate the mechanism with contact, movement and result in one unbroken shot; end on proof of completion.

Reject: round heads, mouths, duplicate leads, mechanisms changing state without contact, rounded non-voxel terrain, readable UI text, names or logos of existing games.

## 10. Paper Stop-Motion

```style id=paper-stop-motion
STYLE: Stop-motion animation of a tabletop diorama built from matte coloured cardstock: visible cut edges, paper fibres, layered flat pieces with soft shadows between them, slightly stepped frame-to-frame movement. Props and effects (rain, smoke, light) are also cut paper. Warm practical light and a shallow miniature depth of field.
```

Character pattern: one fixed sentence per story describing the puppet's head shape and colour, eye dots, body paper colour, joints (brass split pins) and one accessory; copy it verbatim and exactly once per prompt.

Shot pattern: familiar task -> a paper prop does something unexpected -> the puppet's hand operates it with visible contact -> result in the same uninterrupted shot -> reaction.

Reject: live-action hands, CG smoothness, props moving without contact, the puppet's colours changing, effects that are not paper.
