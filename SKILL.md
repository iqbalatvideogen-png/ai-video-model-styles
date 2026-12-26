---
name: ai-video-model-styles
description: "Plans and writes video-model prompt packages for stylised animated shorts in ten looks: classic black-and-white ink metaphors, modern pop (studio-tech or full-colour story), prehistoric cave comedy, cozy storytelling, historical cartoon, amber noir, 1930s rubber hose, hand-painted pastoral gouache, voxel sandbox and paper stop-motion. Each look has a frozen style block, a character block pattern, a timed shot-prompt pattern and a reject list for reviewing generated clips. Use when the user wants an \"AI-generated animated short\", \"Veo / Flow / Kling / Runway / Sora prompts\" in a specific look, \"rubber hose cartoon\", \"1930s cartoon style\", \"cozy animation\", \"amber noir\", \"cave man comedy\", \"voxel / blocky game style\", \"paper stop motion\", \"hand-painted anime-like landscape look\" or \"consistent stylised character across clips\". Defers general prompting method to ai-video-model-prompting."
---

# AI Video Stylized Shorts

Make short stories with a video model in one of ten stylised looks, without the look or the characters drifting between clips. The skill supplies frozen style text, character cards, timed shot prompts and a review gate per look. It does not render anything itself: generation happens on the platform the user chooses, with the user's authorisation and credits.

## When to use

- The user wants a generated (model-made) animated short in a recognisable stylised look.
- Several clips must share the same character and drawing style.
- The user needs a reviewable prompt package before spending credits.

## When not to use

- General prompt craft, model settings, reference sheets and platform quirks: `ai-video-model-prompting` (this skill defers to it).
- Code-rendered looks (deterministic, no credits): `retro-crt-tv-style`, `pixel-art-theater-style`, `mythology-storybook-style`, `silent-slice-of-life-style`, `ted-ed-paper-cutout-style`.
- Character sheets in depth: `character-design-consistency`.

## Inputs

Ask once, batched: source (story, script or topic), look (one of the ten, or "help me choose"), ratio (16:9 or 9:16), total length, platform/model if decided, sound plan (narration own voice / ElevenLabs via `voiceover-direction`, native model audio, music-only, or silent), captions, and whether reference images exist. Do not proceed without ratio and look. Propose 60 s if length is missing.

## Workflow

1. **Look selection.** If the user is undecided, show the ten looks as one line each (name, visual, good for) from `templates/style-blocks.md`. Record the choice in `brief.md`.
2. **Director's proposal.** Story beats (setup -> escalation -> payoff, or the six-beat myth form for legends), cast cards, locations, a shot table with editorial times, prop ownership per shot, sound/caption plan, intended clip lengths from the model's actual supported durations. **Gate:** user approves the proposal. Approval of a topic is not approval of the proposal.
3. **Prompt package.** For every clip, fill `templates/shot-prompt.md`: copy the look's frozen style block and each visible character block verbatim, then write the scene block and the timed action block. Run `python3 scripts/prompt_preflight.py prompts/ --look <id> --cast cast.json` on the final text files. Deliver the package (prompts, reference-image roles, settings, edit and sound notes). This is a complete stopping point.
4. **Representative test (only with authorisation).** Confirm platform, model, ratio, lowest resolution, clip count and credit cost with the user. Generate 1-2 representative clips. Review with the look's reject list. **Gate:** user accepts the test look.
5. **Production.** After the user confirms final resolution and a credit ceiling, generate the remaining clips, review each against the reject list, regenerate only failing clips with targeted prompt fixes, then edit, caption and mix (`video-assembly-render`, `sound-design-mix`).
6. **Final review.** Watch the full edit at 1x with sound; `video-quality-review`.

## Method

### Four blocks per prompt (always in this order)

1. **Opening line:** duration, ratio, "one continuous clip" or planned cuts, audio intent.
2. **STYLE (frozen):** the look's style block, verbatim, identical in every clip.
3. **CHARACTERS (frozen per role):** full character card for each visible role, verbatim. Never "the same character as before".
4. **SCENE:** location, light, a few period or material details, starting positions and prop states.
5. **TIMED ACTION:** `[0-3s] ... [3-7s] ... [7-10s] ...` with anticipation, contact, consequence, reaction; camera per beat; end state.
6. **AUDIO:** SFX cues at contacts; music role; native speech only if chosen, with the exact line.
7. **AVOID:** the look's reject list in prompt form plus "no on-screen text, letters, logos or watermarks" unless text is approved.

### Rules that hold for every look

- No hex codes or technical colour notation inside prompts; use plain colour words.
- One main action per beat; give each beat enough seconds to finish (2.5-4 s).
- Track prop ownership: where it starts, who hands it to whom, where it ends. Scene changes do not reset props.
- One clip, one location, unless the plan says otherwise. Time jumps and wipes are named.
- Captions and titles are added in editing, not generated.
- Never name or imitate a real studio's, film's or game's characters, logos or exact designs. Describe visual qualities generically.
- Never present fictional analogies (cave satire, invented history scenes) as real history.

### Review gates (every generated clip)

Identity (face, head, limb connections, costume) at first frame, contact frame and last frame; look stability (palette, line, texture) vs the frozen block; action readability at 1x (cause visible before effect); prop count and ownership; cut joins; no text artefacts. Mark `pass`, `fail`, `not_checked`. Any `fail` or `not_checked` blocks delivery.

## Variations

The ten looks are the variations. Each has a full frozen block, character pattern, shot pattern and reject list in `templates/style-blocks.md`:

1. Classic Ink (light or dark)
2. Modern Pop (Studio Tech or Story Colour)
3. Cave Comedy
4. Cozy Storytelling
5. Historical Cartoon
6. Amber Noir
7. Rubber Hose 1930s
8. Pastoral Gouache
9. Voxel Sandbox
10. Paper Stop-Motion

## Quality checklist

- [ ] Proposal approved before prompts; prompts delivered before any generation; generation authorised with a credit ceiling.
- [ ] Every prompt passes `prompt_preflight.py` (style block exactly once, full character cards, no hex, no banned names, timed beats cover the duration).
- [ ] Each clip reviewed against its look's reject list with timecoded notes.
- [ ] Character identity holds across all clips; prop states continuous across cuts.
- [ ] Final edit watched at 1x with sound; captions readable and timed to speech or action.
- [ ] Credits/provenance recorded: platform, model, settings, prompt hash, job ids.

## Common mistakes

- Shortening the style or character block in later clips ("same style as above").
- Cramming three locations and five prop handoffs into one 10 s clip.
- Asking the model to render captions or signs.
- Treating a nice still frame as proof of good motion.
- Retrying blindly; always change one named thing per retry.

## Troubleshooting

- **Character drifts to a realistic human:** strengthen the anatomy sentences in the character block, keep framing medium-wide and side-on, remove "cinematic realism" words, attach a clean reference image as identity material.
- **Background style drifts between locations:** keep the style block identical; reduce scene detail to 3-4 items; use the same reference image.
- **Extra limbs or duplicated props:** one action per beat, state counts ("exactly one cup"), avoid simultaneous gestures.
- **Text gibberish appears:** add "blank signs, no letters" to the scene and AVOID blocks.
- **Mouth flapping with external narration:** state "the character does not speak; mouth stays a small closed line".
- **The user wants to see the looks before paying for generation:** show code-drawn reference cards (as in the demo below): one small animated illustration per look plus excerpts of its frozen style block and a timed shot prompt, clearly labelled as illustrations, not model output. Never pass such drawings off as generated clips.

## Works with

- `ai-video-model-prompting` (general method, model settings), `character-design-consistency` (reference sheets), `story-architecture`, `retention-scriptwriting`, `voiceover-direction`.
- `storyboard-shot-planning` (shot table), `video-assembly-render`, `sound-design-mix`, `video-quality-review`, `youtube-publishing-kit`.
- Code alternatives: `retro-crt-tv-style`, `pixel-art-theater-style`, `mythology-storybook-style`, `silent-slice-of-life-style`, `ted-ed-paper-cutout-style`.

### Demo

`examples/demo/` holds a 42 s, 16:9 look book. It is **not model output**: no video model was run and no credits were spent. Five of the ten looks (Classic Ink dark, Rubber Hose 1930s, Amber Noir, Voxel Sandbox, Paper Stop-Motion) appear as animated reference cards drawn in Canvas2D, each with an excerpt of its frozen style block and a timed shot prompt from `templates/style-blocks.md`. The film states on screen, at the start, on every card and at the end, that these are illustrations and that real output needs a video model. Files: `demo.html`, `cc.srt`, `demo.json`, `demo-16x9.mp4`, `preview.gif`, `poster.jpg`. Rebuild from the library root:

```bash
python3 tools/make_demo.py ai-video-model-styles --workers 2
```

To make real clips in these looks, deliver the prompt package (workflow step 3) and generate on a video model with the user's authorisation and credit ceiling (steps 4-5).

Templates: `templates/style-blocks.md`, `templates/shot-prompt.md`. Script: `scripts/prompt_preflight.py`. Example: `examples/rubber-hose-umbrella.md`.
