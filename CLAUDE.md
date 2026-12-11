# RenRe WSD explainer video — project memory

Read this first. It records everything decided so far, so work can continue in a new session (for example by the team lead).

## What this project is

A ~38-second futuristic SaaS explainer video for **RenaissanceRe (RenRe)**, our client. It shows an integration our team built:

1. An employee types in **Claude**: *"I'm visiting the Mumbai office next week — plan my visit and book my desk."*
2. Claude reads their **Microsoft 365 / Outlook** mailbox and finds the flight confirmation (arrival and departure).
3. Claude plans the office days (lands Monday evening → desk Tuesday–Thursday → flies out Friday).
4. Claude fills in and submits the **ServiceNow Workplace Service Delivery (WSD)** catalog item, using custom tools our team built.
5. The request is submitted and Claude confirms with the request number.

Core message: **one message to Claude replaces digging through emails and filling in forms.**

## Status (as of 11 Dec 2026)

- ✅ Script and voiceover approved (voice: Kokoro `bm_george`, UK male).
- ✅ Storyboard approved — canvas: https://claude.ai/artifact/Gixwacp877NE3J7qTaMfVk (source copy in `docs/storyboard/`).
- ✅ First cut rendered: `video/out/RenRe-WSD-explainer.mp4` (38.5 s, 1920×1080, 30 fps, voice + SFX + music). The client-side owner said it is "looking good".
- ⏳ **Waiting on the team lead's screenshots** to replace the placeholders (next section).

## Next step: the team lead's screenshots

The team lead will upload:
1. **Claude responses** from real testing of the integration.
2. **Outlook emails** used in testing (the flight confirmation and so on).
3. **ServiceNow portal / ticket screenshots**: the WSD catalog item form with its real field names, and the submitted ticket.

When they arrive, update `video/index.html` to match them, then ask the team lead what else to change. Placeholders to replace:

| Placeholder now | Where in `index.html` | Replace with |
|---|---|---|
| Catalog item "Office Visit & Desk Booking", breadcrumb, subtitle | `#pb0`–`#pb2` | Real catalog item name from the screenshot |
| Six fields: Requested for, Visiting office, Visit start, Visit end, Desk / space, Purpose of visit | `#pf0`–`#pf5` labels; values in `FV`; timings in `FT` | Real field labels and values; add or remove fields (adjust `FT`, `FBOX`, the grid, and the `FT` list in `audio.py`) |
| Employee "Alex Kumar", avatar "AK" | portal header, `FV[0]`, `#oread` | Test user from the screenshots, or keep a made-up name |
| Request number `REQ0012345` | `#pokb`, `#mdone`, S6 cards | Real number format (e.g. RITM… / WSD…) |
| Flight email: Travel Desk, LHR→BOM, arrives Mon 14 Dec 18:40, departs Fri 18 Dec 09:15 | `#oread`, `#hA`, `#hB`, chips `#chA`/`#chB`, captions | Content from the real test email |
| Inbox demo emails (Priya Shah, IT Service Desk, James Carter, HR Team, Mumbai Office, Ana Ruiz) | `#or0`–`#or6` | Keep as realistic filler, or swap for anonymised real subjects |
| Claude's reply wording | `RSEG`, `#cchip1t`, `#mask`, S6 Claude card | Real Claude response text |
| Does Claude ask before submitting? (currently yes: "Shall I submit…?" + user clicks Submit) | `#mask`, `#mbtns`, user cursor at 25.6–27.3 s | Match the real integration's behaviour |

Use **made-up or anonymised data only**: no real customer or employee personal data in the video.

## The approved voiceover script (≈72 words)

| Line | Starts at (s) | Text |
|---|---|---|
| 1 | 0.5 | Visiting another office next week? Why dig through emails and fill in forms, just to plan it? |
| 2 | 7.2 | Now, just ask Claude. |
| 3 | 10.6 | Claude checks your Outlook, and finds your flight to Mumbai. |
| 4 | 15.9 | You land Monday evening, so it plans your office days, Tuesday to Thursday. |
| 5 | 22.0 | Then it fills in your Workplace Service Delivery request in ServiceNow, and submits it. |
| 6 | 29.8 | One message. Your visit, booked. |
| 7 | 33.5 | RenaissanceRe. Workplace, powered by Claude and ServiceNow. |

Clip lengths (s): 6.06, 1.66, 3.50, 4.93, 5.48, 2.33, 4.27. Pause points used for sync: line 1 at +2.0 s and +4.8 s; line 3 at +1.3 s; line 4 at +1.4 s and +3.3 s; line 5 at +2.5 s and +4.1 s.

## Scenes and timing

| # | Time (s) | What happens |
|---|---|---|
| 1 | 0–7 | **The question.** Mumbai pin drops, week calendar, email cards stack in, empty form with cursor hunting fields, words "Emails. Forms. Dates.", big "?" — then everything collapses to a point of light. |
| 2 | 7–10.3 | **Just ask Claude.** Light expands into the Claude window (Claude colours + logo); the request is typed and sent. |
| 3 | 10.3–15.6 | **Claude reads Outlook.** Claude shrinks left; Outlook swings in; inbox of demo emails builds; search "flight Mumbai"; scan line finds the flight email; arrival/departure highlighted; orange data chips fly back to Claude. |
| 4 | 15.6–21.6 | **Plan.** Claude returns full size, streams the reply; five day cards; Tue/Wed/Thu fill orange; "Creating ServiceNow request…" chip. |
| 5 | 21.6–29.4 | **ServiceNow WSD form** (RenRe-branded portal). Orange "Claude" cursor fills each field as chips fly in; Claude asks to submit; user cursor clicks Submit in Claude; Claude cursor clicks Submit in ServiceNow; "Request submitted" badge. *Owner approved this scene.* |
| 6 | 29.4–33.2 | **Payoff.** Outlook, Claude and ServiceNow mini-cards joined by one line; "One message. Visit booked." *Approved.* |
| 7 | 33.2–38.5 | **End card.** Navy; RenRe logo written on with a pen-glow wipe; "Workplace, powered by Claude + ServiceNow". *Approved.* |

## Look and feel (decided)

- RenRe brand: navy `#0D3A58` (sampled from the logo), tints `#4A6A82`, `#B6C8D6`, `#E7EEF3`, and white. Light background with a slowly drifting grid; navy for the end card.
- **Claude UI in Claude's own theme** (owner asked for this): ivory `#FAF9F5`, sidebar `#F0EEE6`, orange `#D97757`, serif reply text, Claude logo. Orange always means "Claude is acting" (chips, highlights, Claude cursor).
- **Outlook** with its logo and blue header `#0F6CBD`, and realistic demo emails (owner asked for demo emails, not loading bars).
- **ServiceNow portal** branded for RenRe: navy header with the white RenRe logo + "Workplace Service Delivery".
- Fonts: Instrument Serif (headlines), Inter (UI), JetBrains Mono (labels), Source Serif 4 (Claude replies). All bundled in `video/assets/fonts/` (OFL).
- Motion: everything builds in piece by piece, cursors move on smooth curved paths, nothing sits still — "not a static PPT". Burned-in captions at the bottom.
- Sound: owner wants SFX and music **subtle and balanced**. Typing clicks while typing, whooshes on moves, risers, ticks, pops, success chime, brand sting; soft ambient music (90 bpm pad + arp) ducked under the voice. Mix ≈ −16 LUFS.

## How the video is built

Everything lives in `video/`:

- `index.html` — the whole animation. `seek(t)` sets every element's state for time `t` (seconds), so any frame renders exactly. Timings are plain numbers in that function plus the constants at the top of the script (`U_PTS`/`U_CLK` user cursor, `C_PTS`/`C_CLK` Claude cursor, `FT`/`FV`/`FBOX` form fields, `RSEG` Claude reply, `CAPS` captions).
- `audio.py` — synthesizes all SFX and the music bed with numpy, places the voice clips (`VO_T`), ducks the music, writes `out/mix.wav`. SFX event times mirror the animation; **if you move an animation beat, move its sound too.**
- `audio/vo1.wav`–`vo7.wav` — the voice clips. Regenerate with `tools/tts_lines.py` if the script changes.
- `stills.js` — renders chosen frames to PNG for checking.
- `render.js` — renders all 1155 frames with headless Chromium (Playwright) and encodes `out/video-noaudio.mp4`.

### Render commands (run from `video/`)

Check frames first (writes PNGs to `$STILLS_DIR`, default `/tmp`):
```bash
node stills.js 4.0 9.4 13.9 18.0 24.4 27.9 30.5 36.5
```
Full render (~2 minutes):
```bash
mkdir -p out && node render.js && python3 audio.py
```
```bash
ffmpeg -y -i out/video-noaudio.mp4 -i out/mix.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart out/RenRe-WSD-explainer.mp4
```
Needs: Playwright + Chromium (pre-installed in Claude Code cloud sessions), ffmpeg, Python with numpy and soundfile (`pip install soundfile`).

## Other files

- `.claude/skills/` — 85 video/animation skills (HyperFrames, Remotion, explainer-video, motion design…) that load automatically. Sources in `THIRD_PARTY_SKILLS.md`.
- `docs/storyboard/` — source of the storyboard canvas (8 boards).
- `docs/voiceover-samples/` — the three voice options that were compared (Heart, Michael, George). George was chosen.

## Working notes

- Show the team lead a contact sheet of stills before a full render when changes are visual.
- Keep the video 30–40 seconds.
- The Claude and Outlook logos and names are trademarks of Anthropic and Microsoft, used here to show a real integration in a client demo. Check brand guidelines before any public marketing use.
