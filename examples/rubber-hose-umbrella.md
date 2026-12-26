# Example: "The Umbrella That Wanted Sun" (30 s, 16:9, Rubber Hose 1930s)

## User request

> I want a 30-second 1930s rubber hose cartoon about a guy whose umbrella refuses to open in the rain. Music only, no voice. I'll generate in Flow myself, just give me the prompts.

## Skill reply (condensed)

Look, ratio, length and sound are set; the user generates, so the deliverable is the prompt package (no generation authorisation needed). One question is batched: "Do you have a reference image of the hero, or should the prompts be text-only?" The user answers text-only.

## Director's proposal (approved)

| Shot | Edit in-out | Location | Main action | End state |
| --- | --- | --- | --- | --- |
| S1 | 0-10 s | 1930s street corner, lamp post, shop awning | Hero walks in, first raindrops, presses umbrella catch: it stays shut, then springs open upward and flips inside out | Umbrella inverted, hero soaked |
| S2 | 10-20 s | Same corner, closer | Hero argues with the umbrella; it folds itself and hops away; he chases two steps and slips | Hero sitting in a puddle, umbrella hopping off-screen right |
| S3 | 20-30 s | Under the shop awning | Sun breaks; umbrella hops back, opens itself as a sunshade over the hero; hero laughs | Both under the umbrella in sunlight, held 1.5 s |

Prop ownership: exactly one umbrella throughout; S2 ends with it off-screen right; S3 begins with it entering from the right.

## Cast card (cast.json)

```json
{"hero": "ONE original thin-line stick hero: flat paper-white circular face, two black oval eyes, tiny brows and mouth, exactly two short curved black hair tufts; the head touches a short black neck; neck, spine, arms and legs are one uniform thin black line; small white four-finger cartoon gloves; black shoes."}
```

## Prompt S1 (prompts/S1.txt, final text)

```text
Create one 10-second horizontal 16:9 animated clip, one continuous shot with one motivated cut, with no dialogue and no music.

STYLE: An early hand-inked theatrical cartoon look: one thin-line stick hero performing springy, elastic comedy inside finely hand-drawn period background paintings. Confident visible pen contours, inked seams, hinges and worn edges, flat matte paint with sparse brush texture. A subdued palette of dusty sage green, pearl-grey plaster, grey-taupe, pale ivory and tiny faded brick-red accents. Smooth bouncy timing with anticipation, squash and overshoot.

CHARACTERS:
ONE original thin-line stick hero: flat paper-white circular face, two black oval eyes, tiny brows and mouth, exactly two short curved black hair tufts; the head touches a short black neck; neck, spine, arms and legs are one uniform thin black line; small white four-finger cartoon gloves; black shoes.

SCENE:
A 1930s street corner with an inked iron lamp post, a striped shop awning and cobblestones. Grey overcast light. The hero starts at the left edge holding exactly one closed black umbrella in his right glove.

TIMED ACTION:
[0-3s] Medium side view. The hero strolls right with two clear planted steps; the first raindrops tap his head and he looks up with a blink.
[3-7s] Cut closer. He presses the umbrella catch with his thumb; it stays shut; he squeezes harder and shakes it; it springs open upward with a big overshoot.
[7-10s] Wide again. A gust flips the umbrella inside out; rain soaks him; he droops, holding the inverted umbrella, and holds the pose for one second.

AUDIO:
No audio; music and sound effects are added in editing.

AVOID:
Yellow or filled faces, filled torsos, smooth digital shading, saturated colours, modern objects, extra fingers or limbs, a second umbrella. No on-screen text, letters, numbers, logos or watermarks.
```

## Preflight

`python3 scripts/prompt_preflight.py prompts/ --look rubber-hose-1930s --cast cast.json --require hero --duration 10` -> PASS for S1-S3.

## Edit and sound notes delivered with the package

Music master: a cleared 1930s-style ragtime piano piece (user to source; record licence in `review/credits.md`). Cut points on beat. Foley in edit: catch click 3.5 s, spring-open boing 6.2 s, flip whoosh 7.4 s, splash 16.8 s.
