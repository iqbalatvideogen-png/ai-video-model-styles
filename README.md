# AI Video Stylized Shorts

> Model-generated stylised shorts: classic ink, cave comedy, cozy, amber noir, rubber hose, painterly, voxel, paper stop-motion.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.3.1.

Plans and writes video-model prompt packages for stylised animated shorts in ten looks: classic black-and-white ink metaphors, modern pop (studio-tech or full-colour story), prehistoric cave comedy, cozy storytelling, historical cartoon, amber noir, 1930s rubber hose, hand-painted pastoral gouache, voxel sandbox and paper stop-motion. Each look has a frozen style block, a character block pattern, a timed shot-prompt pattern and a reject list for reviewing generated clips. Use when the user wants an "AI-generated animated short", "Veo / Flow / Kling / Runway / Sora prompts" in a specific look, "rubber hose cartoon", "1930s cartoon style", "cozy animation", "amber noir", "cave man comedy", "voxel / blocky game style", "paper stop motion", "hand-painted anime-like landscape look" or "consistent stylised character across clips". Defers general prompting method to ai-video-model-prompting.

## Demo film

[![AI video looks: a code-drawn look book](examples/demo/preview.gif)](examples/demo/demo-16x9.mp4)

**AI video looks: a code-drawn look book**: Five of the skill's ten looks as animated, code-drawn reference cards with excerpts of each frozen style block and timed shot prompt. Not model output: real clips need a video model.
42 s · 16:9 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-16x9.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py ai-video-model-styles`.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/ai-video-model-styles.git ~/.claude/skills/ai-video-model-styles
```

Project-only install: clone into `<your-project>/.claude/skills/ai-video-model-styles` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `ai-video-model-styles` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the ai-video-model-styles skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  rubber-hose-umbrella.md
  demo/
    cc.srt
    demo-16x9.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
scripts/
  prompt_preflight.py
templates/
  shot-prompt.md
  style-blocks.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of DoorlessAI stickman A1-A10. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
