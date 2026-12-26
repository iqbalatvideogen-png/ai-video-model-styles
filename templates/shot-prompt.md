# Shot prompt template

Fill one file per generated clip: `prompts/<shot-id>.txt` (final text only, no comments). Keep this markdown as the worksheet.

## Worksheet

- Shot id / editorial in-out: `S03` / 12.0-20.0 s (source clip 10 s, trim 1.0-9.0)
- Look id: `rubber-hose-1930s`
- Visible roles: `hero`
- Reference images and their input role: `refs/hero-kitchen.jpg` -> identity/style material (not first frame)
- Incoming state (from previous shot's retained out-point): hero holding a closed umbrella in right hand, facing right
- Outgoing state: umbrella open above hero, rain cloud deflated
- Sound plan: external music master; SFX added in edit; no native speech

## Prompt text (copy into prompts/S03.txt)

```text
Create one 10-second horizontal 16:9 animated clip, one continuous shot, with no dialogue.

<PASTE THE LOOK'S FROZEN STYLE BLOCK HERE, UNCHANGED>

CHARACTERS:
<PASTE THE FULL CHARACTER CARD FOR EACH VISIBLE ROLE, UNCHANGED>

SCENE:
<Location in one sentence. 3-4 material or period details. Light source. Starting positions and prop states, with counts: "exactly one umbrella, closed, in the hero's right hand".>

TIMED ACTION:
[0-3s] <framing>. <anticipation and first action>. <visible contact>.
[3-7s] <cut or move, motivated>. <consequence>. <reaction>.
[7-10s] <final action with a visible result>. <end state held for about one second>.

AUDIO:
<Sound effects at contacts, or "No audio; sound is added in editing." Exact line only if native speech was approved.>

AVOID:
<Look reject list as phrases>. No on-screen text, letters, numbers, logos or watermarks.
```

## Preflight

```sh
python3 scripts/prompt_preflight.py prompts/ --look rubber-hose-1930s --cast cast.json --duration 10
```

`cast.json` maps role ids to their frozen card text: `{"hero": "ONE original thin-line stick hero: ..."}`.

## Review record for the generated clip

| Gate | First frame | Contact frame | Last frame | Status |
| --- | --- | --- | --- | --- |
| Identity and connections | | | | pass / fail / not_checked |
| Look stability | | | | |
| Action and cause-effect at 1x | | | | |
| Props and counts | | | | |
| No text artefacts | | | | |

Retry rule: change one named thing per retry and note it here.
