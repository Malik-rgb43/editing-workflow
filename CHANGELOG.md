# Changelog

All notable changes to the public contract of this toolkit are recorded here, newest first.
Format: [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html).
Releases are immutable: a correction is a new release.

Dates and facts here are perishable; each entry states its source where it relies on research
(src: blueprint/REPO_ARCHITECTURE.md section 10, 2026-10-02).

## [Unreleased]

### Added
- `tools/word_align.py`: optional local Hebrew forced alignment (wav2vec2 CTC, Apache-2.0 model, about 1.3 GB, separate `align-cpu` extra) that re-times transcript words to the audio so cuts land on real word edges; refuses non-Hebrew, never downloads without a yes; catalogue entry `wav2vec2-he-align`, docs row in `local-vs-paid`, pointers in `pro-video-editor` and `captions-transcription`.

## [0.8.0] - 2026-12-09

Everything a real install on a clean Mac found (macOS 14.6, Apple Silicon, 8 GB, 2026-12-08), plus a full check of every command the skills give against the real tools.

### Fixed
- **The plugin came from a repository that does not exist.** `PLUGIN_SOURCE` pointed at `GabrielGel/editing-workflow` (404). The installer now uses the GitHub repository the student's folder was cloned from (`clone_plugin_source`), falls back to `Malik-rgb43/editing-workflow`, and when the plugin stage fails it tells the agent to re-run with `--skills-via copy`.
- **macOS never builds with Homebrew.** On an older macOS `brew install ffmpeg` built about 25 packages from source for over 30 minutes. New `bootstrap.py fetch-ffmpeg` downloads a ready-made FFmpeg 9.1 + FFprobe (Apple Silicon or Intel) from ffmpeg.martin-riedl.de, with the SHA-256 pinned in the installer, into `~/.local/bin`, and runs a test encode. uv comes from the official astral.sh installer (`fetch-uv`, then `uv python install 3.12`), Node from the nodejs.org `.pkg`, yt-dlp from `uv tool install`, git from `xcode-select --install`. `--install-missing` runs these routes.
- **`huggingface_hub` is in the `asr-cpu` extra** and in the speech environment the installer builds, so the Hebrew model download works the first time.
- **`~/.local/bin`:** the installer finds programs there even when it is not on PATH, adds it for the programs it starts, registers `uvx` servers by full path (the Claude app does not read the shell PATH), and `bootstrap.py path-setup --yes` adds one marked line to the shell profile. `uninstall` removes that line.
- **Connectors:** Tripo runs with `--with "mcp<2"`, because 0.1.2 breaks on mcp 2.x. Its key is read from the Tripo Blender add-on (checked in the code), not from an environment variable, and the steps say where to make it. Iconify (1.0.1), shadcn (4.24.1) and the Blender connector (2.5.0) are pinned and registered by `add --yes` with no manual step. The Blender add-on start-up steps are written out in full.
- **Pexels has paused new API keys.** Pixabay is added as the free stock route (`PIXABAY_API_KEY`, `add pixabay`), and existing Pexels keys still work.
- **GSAP was loaded from a CDN that `hf_preflight` blocks.** GSAP 3.14.2 is now pinned in `package.json`. `new_project.py` copies it to `hf/assets/gsap.min.js` and points `index.html` at it, and the `hf-blocks` demos load it the same way.
- **Skills now match the tools.** `hf_deliver.py render|verify` forms, `hf_mix` before every render (`--mix` takes only its wav), `qa_delivery.py run`, `render_lock.py run --job`, the real QA flags and the `sheet`/`frames` forms are fixed in every skill, playbook, technique and benchmark. `hf_deliver` now refuses a `--mix` file with no audio and names the fix.
- **The sample project passes the toolkit's own checks.** All lines read at 17 characters per second or less, and it is generated into the same `projects/` folder that `new_project` uses. The docs give the command to continue it.
- **Caption safe area:** the caption block sits at bottom 470 px with sides 140/192 px (the toolkit rail, bottom edge at y 1450), and the typed caption uses the same sides.
- **Hebrew prefixes** with a maqaf or hyphen ("ב-", "ו-") never end a caption line or cue. They are glued to the next word with a no-break hyphen, in the caption block and in `captions_export.py`.
- **`new_project.py` on an existing slug** says how to continue the project and how to start a new one. Re-running it on the same project counts identical files as already copied and prints "reused", and `--init-hyperframes` works next to the scaffold files.
- **`apply` updates an older installed plugin** (`claude plugin marketplace update` + `claude plugin update`): before, an update said `unchanged` and left 0.7.0 installed while 0.8.0 shipped.
- `hebrew_fonts.py spec --font` no longer crashes when the font and the spec are on different Windows drives.

### Changed
- **The warehouse is the review room, ON by default.** It is the page the course shows: fix, like and note, drawing on the frame, versions, and approve or send to Claude. `set --off` turns it off. **The older plain notes page (`notes_board.py`) is removed**: it duplicated the warehouse, and a real student got it instead of the warehouse. When the agent is waiting, the page now says "sent to Claude ✓" (a heartbeat from `wait`) instead of asking the user to paste a message. "Show in folder" works in Finder on macOS.
- **Student screens are always dark**, like Gabi's PDFs: a Mac in light mode got a pale page. The warehouse notes box has a **mic button**. The Claude app's browser pane blocks the microphone, so the button then points to the system's own dictation (Fn twice on a Mac, Win+H on Windows).
- **One sign-up link per paid service**, shown as the plain sign-up link: no label, no disclosure line, no "support us" question, no second link (owner decision 2026-12-09). Asked directly, the agent says it is a referral link.
- **INSTALL.md:** new step install-00 shows ONE list of everything missing (`bootstrap.py prereqs`). It adds rules for typing passwords and for long waits, keeps "connected" from installing the local speech environment, gives step-by-step sign-in through `claude` in a terminal (`/mcp`, then Authenticate), and adds an explicit "quit and reopen the Claude app" step. Higgsfield's free plan generates nothing, and the docs now say so before the student signs up. ElevenLabs results are saved as an mp3.

## [0.7.0] - 2026-11-09

### Fixed
- **The warehouse review page works in a narrow window** (2026-11-09, owner request; checked in the app's browser pane at 559 px, at 390 px and at 900 / 1400 px): below 820 px the player column collapsed to 259 px and the notes panel was drawn over the timeline (the timeline was 0 px high), so notes could not be placed. Now the page is one scrolling column (player, controls, timeline, composer, then the notes with the send / approve buttons kept at the bottom), the library becomes one column with the folders in a sideways row, and below 560 px the top bar, controls and cards tighten. CSS only (`tools/warehouse/ui/app.css`); wide layouts unchanged.

### Added
- **Anti AI look, above all in captions and motion graphics** (2026-11-09, owner request): new reference `pro-video-editor/references/anti-ai-look.md` (the tells in captions, motion, graphics, type, layout and sound, why each reads as AI, and what to do instead) and a static scan `pro-video-editor/scripts/ai_look_scan.py` (AL01-AL11: preset easing, `gsap.defaults`, fade-up, bounce, even staggers, linear visible moves, blur-in, glow / gradient text, emoji, feature pills, default UI font; warnings, `--strict`, `ai-look-ok: <reason>`). Wired into `pro-video-editor` Step 4 / 5, `scripts-by-step.md`, `captions-transcription` step 7, the critic brief, the visual review and the notes classification.
- **The toolkit's own blocks no longer move like defaults**: all nine `hf-blocks` use designed cubic-bezier curves (the motion kit's values) instead of `power*` presets, no fade-up presets, uneven reactions instead of even staggers, no linear visible moves; `ai_look_scan.py hf-blocks` passes and `hf_blocks.py verify` admits all nine. `caption`: chunks swap on a cut, a short entrance / exit only next to a pause, karaoke on every word is now optional (`karaoke`, off by default) and emphasis goes only to the words in `stress`. `typed-caption`: the stressed word takes the accent colour (no gradient text, no glow; palette `--hfb-accent` replaces `--hfb-grad-a/b`).
- **Caption style board**: the animation options now start with "swaps on a cut" and "settles" (`cut`, `settle` in `make_board.py`); blur-in and scale-in are no longer offered.
- **Motion kit for easing and timing** (2026-11-09, owner request): `pro-video-editor/motion-kit/` bundles motion-kit by Hugh Phan (MIT, commit 6173e5c): `motion-kit.js` (seek-safe GSAP helper: hand-shaped bezier curves by name, `dur(px, weight)`, uneven `react(i)`, arcs, exits, springs, text treatments), `LIBRARY.md` and `RULES.md`. `pro-video-editor` Step 4 copies it into `hf/assets/` and authors every move with it; `references/camera-and-motion.md` has the new section 'Easing and timing' (no linear on a visible move, no single preset such as `power3.out` on everything) and its examples use kit curves. Registered in `licenses.toml` (third_party, MIT) and NOTICE.
- **Gabi's brand on every student screen** (2026-11-03): the choice board, the notes page, the storyboard board and the warehouse now use the violet palette (`#0B0910` / `#17131F` / `#7C5CFF`) with embedded Karantina Bold headings (OFL-1.1 subset, Hebrew + Latin) and Heebo text; Consolas for code and timecodes. Still no network. Karantina is registered in `licenses.toml`; the warehouse serves its own font files.
- **The client warehouse now ships with the toolkit** (2026-10-23, at the request of its author Gabriel Gelman): a copy of `GabrielGel/video-warehouse` (commit 2cc04d2) lives in `tools/warehouse/` and is OFF until the user says yes. `warehouse_link.py set --bundled` turns it on (after the page's own `--self-check`), `library <folder>` sets the user's client folders (writes only the warehouse's `config.json`), `shortcut` writes a Desktop launcher (Windows). Its page key, caches and config live in `~/.avc/warehouse-state` (`AVC_WAREHOUSE_STATE`), so a toolkit update never wipes them. Changed from the original: no personal default paths (`library_root` is empty until set), the state folder, an ASCII launcher name. New skill `approved-to-client-folder` (15 skills). INSTALL.md install-10 asks the question; NOTICE credits the author (BOM class: owner-authored contribution, covered by the `tools/**` rule). Open: the source repository has no LICENSE file; ask the author to add one.
- **Optional client warehouse** (the local review room for every client video; first built as a link to the separate repository, see the entry above for the bundled copy):
  - `tools/warehouse_link.py` finds it (`--repo`, `AVC_WAREHOUSE_REPO`, or `~/.avc/warehouse.json` written by `set`, which runs the warehouse's own `--self-check` first), reports `status` (found, projects folder, port, page running, notes waiting) and runs its commands (`run -- serve|add|wait|inbox|reply|url`) with the toolkit's projects folder and `AVC_WAREHOUSE_PORT`. Not connected is a normal state.
  - `revision-notes-handler` gets the section 'With the warehouse': `inbox` at session start, `add` + `wait` instead of `notes_board.py`, note kinds (fix / keep exactly as is / consider) and drawings, `reply --resolve` after each fix, approval to `render-qa-delivery`. `video-brief-intake` and `pro-video-editor` continue a project the warehouse already made ("יש גלם חדש במחסן: <slug>") instead of running `new_project.py`; `render-qa-delivery` points at the warehouse's `approved-to-client-folder` after delivery; the router has the rows and cues.
  - `connections.py` lists it as an optional local tool; the SessionStart hook lists projects whose notes or approval arrived while the agent was away (read-only).
  - New docs `docs/en|he/client-warehouse.md`; AGENTS.md rule 13 and the repository paragraph mention it.

### Fixed
- **Render, Studio and `new_project --init-hyperframes` failed when the tools ran from a git clone without `node_modules`** (live run 2026-10-08: `npx canceled due to missing packages and no YES option: ["hyperframes@0.8.141"]`). The engine lookup (`src/core/hf_engine.py`) only looked next to the code, then fell back to a bare `npx --no-install hyperframes`, which asks npm for the newest release. It now also finds the pinned engine in the installed toolkit home (the folder in `~/.avc/install-manifest.json`, then the installer's default folders), only when that copy is exactly the pinned version, and the last-resort npx call always names the pin (`hyperframes@<pin>`); with no exact pin there is no npx fallback. `doctor` checks the version the same way. Unit tests added; checked live from a copy without `node_modules` (found 0.8.98 in `~/.avc/toolkit` and ran it).

## [0.6.1] - 2026-10-08

### Fixed
- **The "approve" button did nothing** on the notes page (`revision-notes-handler`) and on the storyboard page (`pro-video-editor`). The pages asked for confirmation with the browser's `confirm()` dialog, and the Claude app's browser pane answers it with "no" at once without showing it (measured 2026-10-08), so the approval was never sent. The pages now confirm on the page itself: the first click changes the button to "click again to approve", and the second click sends. No board uses a browser dialog any more (regression tests); checked live in the browser pane on both pages.

## [0.6.0] - 2026-10-08

### Added (owner decision 2026-10-08: ideas adopted after a review of another open-source video toolkit; everything written here, nothing copied)
- **No silent changes:**
  - `pro-video-editor/scripts/promise_check.py` locks what was approved: length, aspect, captions, music, voice, and each storyboard beat's roll, source, shot and order.
  - Before the draft it checks what was built against that lock. A change nobody asked for (a failed generation turned into a still, music dropped, a zoom swapped for a full screen) fails until it is asked and recorded with the user's words.
- **Storyboard sameness warnings** (`storyboard_board.py`):
  - runs of one shot size, or one shot size on more than half of the beats;
  - the same image reused, too many text-only beats, repeated neighbouring beats;
  - the signature device on more than 2 beats.
  - New beat fields: `shot`, `signature`, `text_only`, `hero`.
- **New tools:**
  - `tools/music_fit.py` picks the window of a long track for the video's length: it starts on a downbeat, ends on a bar or fades, and puts the rise on the payoff. `hf_mix` gains music `in` (an offset into the track) and `dropouts`.
  - `tools/speaker_turns.py` gives speaker labels per word from separate mic tracks or stereo channels, with no model.
  - `tools/screen_zoom.py` maps a screen recording: where it changes, zoom keys ready for `camera_path`, dead time, and narration lines with no matching action.
  - `tools/analyze.py` marks each shot `still`, `still_push` or `motion`.
- **New kinds of video:**
  - **Montage** (footage + music, no voice): register, holds counted in beats, hero shots, one dropout, ambience L-cuts.
  - **Screen demo / tutorial**: playbook `wf-screen-demo.md`, a readability rule (UI text >= 40 px at 1080 width, <= 2x), dead time cut, the cue check on the cut timeline.
  - Rubrics for both.
- **Translated captions and language versions:**
  - `captions-transcription` translate mode: a glossary of terms never translated, the translation approved before it is placed, layout mirroring on a direction change, claims re-checked; `scripts/translation_check.py`.
  - `video-variants-exporter` gains a `language` axis.
- **First requests:**
  - After the install, and on a vague first message, the agent offers exactly 3 ready requests matched to what is connected.
  - New gallery `docs/en|he/first-requests.md`.
- **Reference feasibility:** the style options say per borrowed device: possible here locally / needs a connection (paid gate) / not reproducible.
- **Paid pilot:** before a batch of more than 3 generations, one representative sample is approved first. A project estimate can be made from a reference's cut rate.
- **Craft:**
  - the critic sweeps the whole film for each kind of finding, and a blocking finding carries a concrete fix;
  - voice samples start with the hardest line;
  - room tone under joins;
  - captions never repeat on-screen text;
  - explainer story logic;
  - stock search craft.

## [0.5.1] - 2026-10-06

### Changed (owner decision 2026-10-06)
- **Blender gets its own yes/no question during the install** (INSTALL.md install-09). The question tells the student that this is where the 3D is built and gives the size (Blender 5.2.2 LTS: 348 MB Windows, 330 MB macOS Apple Silicon, 366 MB Linux; blender.org, 2026-10-06). On yes: `add blender --yes --install-missing` (winget / brew; by hand on Linux and Intel Macs).
  - The installer now finds Blender in its default install folder too (`search_paths` in the catalogue), since Blender is often not on PATH. `add blender` prints the download size when it is missing.
  - The Blender connector (`blender-mcp`) stays a separate, optional question in install-10.
  - `pro-video-editor` asks the same question when a video needs 3D and Blender is missing.

## [0.5.0] - 2026-10-06

### Changed (owner decisions 2026-10-06: show the work, never assume the language, guidance pass over every skill)
- **Shown, not described.** New AGENTS.md rule 13. Every screen opens in the browser pane, unasked:
  - **Moodboard + storyboard before any composition code** (`pro-video-editor` Step 3b; `scripts/storyboard_board.py` check/grab/build/serve, 9 tests). The page holds the look (story, feel, palette, type, signature device, references labelled "not ours"), a real key frame of every beat marked A-roll / B-roll / graphic, and the A/B rhythm bar. The user approves the whole board, or writes notes per frame.
  - **The caption style board** (font + animation + height) before any caption, also under full control. `hebrew_fonts.py spec --caption-style --still`.
  - **The notes page** after every draft render, in the same turn.
  - **The Studio** at the start of every session. The plugin's `hooks/hooks.json` SessionStart hook runs `tools/session_hint.py`, which is read-only and starts nothing.
- **Never assume the language** (AGENTS.md rule 12):
  - `transcribe`, `prep` and `analyze` default to `--language auto`. `word_retime` inherits the language from words.json.
  - The Hebrew-tuned model refuses other languages (exit 2, nothing written) and prints the multilingual route: `Systran/faster-whisper-large-v3`, MIT, 3,087,284,237 bytes, verified 2026-10-06, downloaded only after a yes.
  - **`hebrew-captions-transcription` is renamed `captions-transcription`** and owns captions in any language. `hf_blocks caption-words` detects every right-to-left script (Hebrew, Arabic, Persian, Urdu).
  - New `tools/captions_export.py` writes SRT/VTT/TXT sidecars from words.json.
- **Rounds:** each round has ONE draft render (`--draft`) with the notes page on it. The delivery render runs only after `approved`, logged as `render_delivery` by `ledger_summary.py`.
  - New note classes: `restructure` (show the new order, ask before patching) and `music-swap` (audio-only + licence row).
- **Intake:**
  - Round 0 goes in ONE message: purpose, who decides, speech + caption language, consent, missing facts. CAP is blocking.
  - Full control decides taste, never facts. FILE is a said-back default.
  - `pro-video-editor` Step 0: Round 0, `new_project.py`, `prep.py --language` (`--ref-detail full` with a reference).
  - The router gives every production one owner (`pro-video-editor`, with the intake as its Step 0) and writes `_work/connections.json` + `_work/handoff.md`, which the other skills read instead of checking again.
- **Boards:** any visual choice with 2+ options goes on a board. The board has a new option kind `image` (1-4 real stills per option), used for reference-style options.
- **Other skills:**
  - Video prompts cover non-Seedance models and share ONE look with the stills (`shot_id`, `LOOK:` line).
  - Stills feed the storyboard.
  - The paid-spend gate reads prices today only, and an MCP's own "no confirmation needed" never replaces approval of a number.
  - Colour keeps the source fps (`color_render --fps source` is the default) and has a fallback when its tools are missing.
  - video-analysis no longer promises song identification.
  - The draft is scored against the benchmark rubric by a fresh-eyes reviewer before the draft render.

### Changed (owner decision 2026-10-04: a way of thinking, not templates)
- **One central editor skill, `pro-video-editor`, replaces the five per-type skills** (`talking-head-editor`, `testimonial-editor`, `ad-promo-editor`, `motion-graphics-builder`, `ai-generated-video-editor`). It is a method like `video-analysis`:
  - perceive everything; understand the intent; decide every discipline with a reason; build while the user watches; review as an editor;
  - plus how the best editors think, which skill and which connection to use when, how to read the evidence, and a mistakes table from real runs.
- Their knowledge is kept whole, regrouped by editing discipline into 13 references (story, cutting, camera, visual beats, type and colour, cutout, sound, honesty, AI footage, safe zones, render traps, rounds, dated facts). Ten evidence scripts moved with it.
- Removed: the two template-format linters (`ad_gate_check.py`, `motion_spec_check.py`), the talking-head starter, and `new_project --starter`.
- The router sends every edit to `pro-video-editor`; the kind of video is context in the handoff note.
- `motion_qa --cuts` accepts seconds (a value with a decimal point); `hf_deliver` aims loudnorm 0.5 dB under the true-peak gate.
- Learned from a strong public launch-film prompt and its measured result (2026-10-05):
  - `pro-video-editor` gains five thinking principles: the voice is the timeline; the music is the grid; one continuous camera; prove the claim in the picture; a number for every taste;
  - it also gains "What a strong spec answers" (inputs with defaults, script, voice, direction, structure, sound, build, gotchas, start), the checkpoint ladder (script -> voice takes -> stills -> Studio -> one render), seven new mistake rows, and `references/worked-example-launch-film.md` (a paraphrased spec next to the measured film);
  - `frame_qa --allow t0-t1` records single-frame jumps inside a PLANNED fast run as `pop_allowed` (info); every other jump still fails;
  - `video-brief-intake` asks for every input once, each with a stated default (claims and rights never defaulted);
  - `render-qa-delivery` checks the voice-over-music level per phrase.
- New tools and blocks for voice-and-music pieces (2026-10-05; tested on synthetic signals, on real FFmpeg mixes and on a real 52 s Hebrew talking head):
  - `tools/word_retime.py`: speech chunks split at pauses of at least 100 ms; each chunk's first word pinned to its measured onset (1 ms). Fast mode re-uses words.json; `--model-dir` re-transcribes every chunk on its own;
  - `tools/vo_clean.py`: long pauses cut to a set length from their middle, phrases levelled toward the median with gain changed only in pauses, and the word table re-timed through the same cuts;
  - `src/core/vo.py`: the shared, pure audio functions;
  - `hf_mix`: SFX `"align": "peak"` (the measured peak lands on the event, trimmed around it), and `vo_over_music` per phrase on the stems after ducking with an optional target;
  - blocks `typed-caption` (letters from measured onsets, caret, step-back, a stressed word in a gradient with a glow, shrink-to-fit) and `liquid-glass` (frost, a refracting edge ring along the shape's normal, milk, sheen, rim, shadow, a pastel aura). Both are admitted by `hf_blocks verify` and checked on stills.

### Added
- `tools/hf_studio.py`: opens the project in HyperFrames Studio (owner rule, AGENTS.md rule 10) with the pinned engine; probes the server after start (some agent hosts kill background children) and offers `--attach` for the host's background command; the URL carries `?p=<project>` because every project is called `hf`.
- `color_fit --bound NAME=LO:HI`: narrows one parameter when the fit pins it (a backlit shot pinned `ev` at +1.5 and blew out the background).
- Intake Round 0 (question banks): the concept and who decides it (full control = the agent decides and shows its decisions), and the caption language, asked first and never assumed.
- `tools/connections.py` and a "Start: connections (API, MCP, CLI)" step at the top of every skill (owner rule 2026-10-05, AGENTS.md rule 11): what is connected on this machine, grouped by job (CLIs on PATH, API keys by presence, MCP servers by name from the Claude Code / Codex config files; about 1 s, nothing is called, no value is read), plus the agent's own tool list for claude.ai connectors; the agent decides use / not needed / fallback, says it in one line, then continues. The router writes the decisions into the handoff note so the owning skill does not check again.

### Fixed (found by end-to-end runs on real footage, 2026-10-04)
- `hf_segment`: the root is never a clip; persistent layers do not force snapping; trims clip the tail; trimmed hosted sub-compositions warn `sub_restart`.
- `hf_deliver`: `data-deliver-width` crops the 1088 canvas to 1080 at mux (the right-edge trap, re-verified).
- `motion_qa --cuts / --cuts-from`: jump cuts are masked instead of reported as camera stutter.
- `color_scopes`: a detector-found face is not rejected by the fixed-ROI hue guard.
- `prep`: the cache key includes the tool file (a fixed tool no longer returns a stale result).
- `transcribe`: no-VAD hallucinations (one word stretched over 16 s) are flagged `suspect` and exit 2 with a `--vad` hint.
- `caption` block: a chunk never crosses a sentence break - it also ends at a word ending in punctuation and before a pause of 0.35 s or more (it used to cut every N words).
- `hf_preflight`: `font-family: var(--x, sans-serif)` no longer reports a phantom family `sans-serif)` (a named fallback is still checked), and a timed composition root/host is no longer flagged `missing_clip_class`.
- macOS CI: the board servers skip HTTPServer's reverse-DNS lookup (it took more than 5 s on the runner) and the tests wait up to 30 s.

## [0.4.0] - 2026-10-04

### Added
- **Claude Code plugin `editing-workflow`** (`.claude-plugin/plugin.json` + `marketplace.json`, validated with `claude plugin validate`, installed and listed in an isolated config folder from a path with Hebrew letters: 17 skills, about 2.2k tokens always-on). It points at `agent-content/skills/` (no second copy). The installer now installs it by default (`--skills-via plugin`; `--skills-via copy` keeps plain folders; Codex always gets copies), records it in the manifest, verifies it, and removes it (and the marketplace entry only if it added it) on `uninstall`.
- `src/core/hf_engine.py`: one place that finds the pinned HyperFrames engine (never `npx` downloading whatever version npm serves) and refuses non-ASCII engine paths; `hf_deliver`, `hf_segment`, `new_project` (runs `init` first in an empty `hf/`) and `doctor` use it.
- Installer: the toolkit folder falls back to an ASCII folder (`C:/avc-toolkit`, `/Users/Shared/avc-toolkit`, `/var/tmp/avc-toolkit`; `AVC_ASCII_BASE` overrides) when the home path has non-ASCII letters, because `hyperframes init` silently writes nothing there (found by a live run 2026-10-03).

- The tools the skills had marked "planned" now exist (all tested on synthetic clips with real FFmpeg; none re-scored on real footage):
  - `color_fit`, `color_render`, `color_check` (+ `src/core/colour.py`): a named-parameter grade fitted toward a NAMED preset, baked as two 65^3 LUTs blended by a soft person matte, then measured for `grade_gate.py`. `color_render` forces `accurate_rnd` in the final pixel-format conversion (FFmpeg 8.1's default left the right-most columns black on a 360-wide clip) and a test checks the edge columns.
  - `cutout` (+ `src/core/matte.py`): transparent speaker video (WebM VP9 alpha or ProRes 4444) per shot segment, cached by decoded content, choked (erosion + blur), verified (size, exact frame count, non-empty alpha). Routes: `native` (HyperFrames), `onnx` (your own MODNet-style file), `external` (an alpha you made, for example with RVM).
  - `analyze` and `frames` (+ `src/core/analysis.py`, `src/core/audio_analysis.py`): produce the `analysis/<video>/` folder that `validate_analysis.py` accepts. Honest limits are written into the files: the cut detector was scored on only two hand-labelled real clips (see Changed); the sound analysis is signal-only (loudness, silences, transients, tempo/key estimates with half/double-time to be audited by the reader); no sound is named, no song identified.
  - `ui`: search and read shadcn-style registries (licence tier next to every hit, 7-day offline cache, `add-command` prints text only, 21st.dev is never queried).
  - `hf_blocks` + `hf-blocks/`: seven blocks (`voice-orb`, `task-steps`, `boarding-pass-stamp`, `notification-stack`, `film-burn`, `speaker-cutout-behind`, `caption`) each admitted by `hf_blocks.py verify` (seek-safe scan + `hyperframes check` in an empty project). The first run of the admission test rejected two blocks (text overlap, contrast, overflow); they were fixed, not waived.
- `docs/en|he/local-vs-paid.md`: what each local model replaces, the exact download source, byte size and licence (read from the hosts on 2026-10-03), and the gaps: no supported local Hebrew voice (Kokoro has no Hebrew), no local video generation.

- Speed-ups for a first edit (2026-10-04; the time each one saves is NOT measured):
  - `tools/prep.py`: one background command at minute 0. It runs, one step at a time under the lock: sheet, transcript, source cuts, faces, colour scopes and reference analysis.
    - It writes to `hf/data/` and `_work/prep/prep.json`.
    - `--plan` shows the steps first. Nothing is downloaded.
    - A step that cannot run is recorded as `not_run` with the tool's own reason; unchanged steps are cached.
  - `revision-notes-handler/scripts/notes_board.py serve <draft>`: a review page with the video, timed notes (a point, a range or a general note), frame and second stepping, and one "שלח הערות ✓" button.
    - The command exits with the numbered notes and the frame-strip times of each note, so the user pastes nothing.
    - Same guards as the choice board.
    - Tested live in a browser: seeking with range requests, a reload keeps the notes, and the send arrives.
  - `new_project.py --starter talking-head`: a DRAFT `PROMPT.md` and `BRIEF.md` with the house preset v1 defaults already typed in and every open question marked ASK.
    - The intake ledger check still fails it until those questions are answered, and approval is still required.
- `tests/unit/test_skill_scripts.py`: CI now runs every skill script's `--self-check` and `test_*.py`; before this, nothing ran them automatically.
- Student screens redesigned (2026-10-04, owner's picks: "pro editing suite", black + gold, follows the system light/dark setting, medium motion, Heebo).
  - Both screens share `scripts/ui/tokens.css` and an embedded Heebo subset (OFL-1.1, 50 KB WOFF2, the only bundled third-party file; registered in `licenses.toml` and `THIRD_PARTY_NOTICES.md`).
  - Sources: 21st.dev references (Filmstrip Scrub: timecode chip and tick ruler; AI Approval: each final action states its consequence) and the UI/UX Pro Max "Luxury/Premium Brand" palette. Still offline; no React.
  - Notes board:
    - a monitor with an SMPTE timecode chip and a seconds ruler under the timeline;
    - notes shown on the timeline (gold dots for points, champagne bands for ranges), playable range notes and in-place editing;
    - "−1 frame / +1 frame / −1 second / +1 second" buttons and NLE keys (I/O/J/L, Space);
    - a "מה הלאה?" panel with "שלח הערות (N) ✓" and a new **"מאשר, אין הערות ✓"** (the server exits with `status: approved`).
  - Choice board: decision progress ("2 / 6"), numbered tabs that turn green when answered, a gold ring and check mark on the picked card, and a bottom bar whose confirm button says what happens next.
- Hebrew fonts to choose from:
  - `visual-choice-board/references/hebrew-fonts.json`: 19 OFL Hebrew families checked on 2026-10-04 against Google Fonts' metadata and the google/fonts repository, with file sizes, styles and E03 legibility scores. Karantina is flagged: in E03 "לבזבז" read as "לבובו".
  - `scripts/hebrew_fonts.py`: `list`, `fetch` (without `--yes` it only prints the plan), and `spec` (a font decision embedding the fetched files).
  - New rule (visual-choice-board rule 8, captions, intake question bank, talking-head starter): if the user names no font, show a font board and never default silently. "You choose" means Rubik, stated as a default.

### Changed (review pass, 2026-10-03)
- Visual choice board: the export button is now **"אישור הבחירה ✓" / "Confirm my picks ✓"**. New `make_board.py serve DIR` serves the board on 127.0.0.1 and exits with the verified picks when the user confirms, so the agent gets the decision without an export or paste. Guards: a per-run token, an Origin check, a 1 MB cap and a CSP that allows no other request. The file on disk stays network-free.
- Cut detector (`src/core/analysis.py`):
  - it compares unique pictures, so pulldown and stepped (12/15 fps in 60) footage no longer counts every repeat as a cut;
  - a camera move is rejected only when the aligned residual is also small;
  - soft cuts are placed on the strongest frame;
  - scored by hand-labelled cuts on real footage on the reference machine: F1 0.69 -> 0.89 on the tuning clip, unchanged 9/9 on a held-out clip.
- Music analysis (`src/core/audio_analysis.py`):
  - tempo, beats, `cut_on_beat` and key now come only from **beat regions**: 4 s windows that agree on one tempo, with hysteresis;
  - speech-only clips report no music instead of a tempo;
  - audio is trimmed to the video span.
- `color_fit`:
  - white balance is fitted only against a declared neutral (`--neutral-roi`, black or sky patch) and is otherwise locked (`wb_locked`);
  - a skin dead-band stops it from chasing noise;
  - reported active bounds exclude parameters left at identity.
- `color_scopes`:
  - a skin region whose mean colour cannot be skin (hue outside 70-170 degrees or chroma < 5) is recorded as `skin_rejected` and counts as no person;
  - `face_roi` respects the frame aspect ratio and a 1 s gap limit.

### Fixed
- Tests no longer risk writing to `C:/` when they simulate a Hebrew home folder.
- `transcribe --model-dir` on a folder without `model.bin` now refuses (exit 2) with a clear message instead of crashing (exit 3).
- `revision-notes-handler` pointed at `sheet --range ... --fps`, which does not exist; it now uses `sheet --times`.
- `color_render` / `cutout`:
  - a VP9-alpha WebM matte is decoded with libvpx so that its alpha is read (FFmpeg reports such files as `yuv420p`);
  - `--matte-offset` refuses a matte that does not cover the pre-roll;
  - the output is capped at the exact frame count, because `alphamerge` added one frame;
  - concat lists use ASCII names;
  - the u2net first-run download (about 176 MB) is announced before it starts.

## [0.3.2] - 2026-10-03

### Removed
- fal.ai, Pixabay, Unsplash, Figma, Notion and the Adobe Express docs MCP are gone from the integrations catalogue, the install questions, the docs, the tests and the MCP reference. (Hyper3D was removed in 0.3.1.) The stock-media group is now Pexels and Iconify. Premiere / After Effects bridges stay. Rights notes about stock licences in the skills' references are kept: they are licence guidance, not offers.

## [0.3.1] - 2026-10-03

### Changed
- **Privacy:** no details of the author's computer or accounts remain in the current files. Hardware specs are replaced by "the reference machine" (OM) with the note that its details are intentionally not published; local usernames, folder names and the private research repository name were removed from tests and scan rules. (Earlier commits and tags still contain the old text.)
- 3D: AI model generation (Tripo) is used only if the student connected it; otherwise Blender builds the model (Three.js if the student chooses it). See `three-d-decision.md` section 1b.
- The offered list of services to connect is shorter: stock media = Pexels and Iconify; no fal.ai; no design-and-notes group (Figma, Notion, Adobe Express). Hyper3D was removed from the references.

## [0.3.0] - 2026-10-03

### Changed
- **Repository split revised (ADR 0005).** This repository now owns the installer (`install/bootstrap.py`), the integrations catalogue (`integrations/catalog.toml`) and sign-up links (`integrations/referrals.toml`), `INSTALL.md` and the install docs. `claude-code-setup` only prepares Claude Code (credit-saving `CLAUDE.md`, Playwright MCP, Superpowers plugin).
- `INSTALL.md` rewritten: before installing, the agent tells the student what is downloaded, what changes and which questions will be asked; **all optional MCP / CLI / API questions (Q1-Q8) live in install-09**; a new explicit HyperFrames step (install-08: browser and `doctor`) and a final report to the student (install-13).
- The installer no longer has `fetch` or a cross-repository pin: this repository is complete on its own.

### Added
- `package.json` + `package-lock.json` pin **HyperFrames 0.8.98**. Nothing of HyperFrames is stored here: `npm ci --ignore-scripts` downloads it from the official package. (Before this, the engine stage of `apply` was skipped because no `package.json` existed.)
- `docs/decisions/0005-repository-split-revised.md`.

## [0.2.1] - 2026-10-03

### Removed
- `seedance-prompting`: the phone-style UGC preset (`owner-phone-ugc`), its worked example, lint rule P08 and its eval cases. The skill keeps the cinematic preset, the vendor-short profile and custom prefixes; a casual or phone-style look now goes through `vendor-short` or the user's own prefix.

## [0.2.0] - 2026-10-03

### Added
- 11 tools, each fail-closed and tested on real FFmpeg media: `hf_mix`, `source_cuts`, `motion_qa`, `motion_scan`, `seg_diff`, `grade_bake`, `aroll_cut`, `render_watch`, `face_center` (YuNet model supplied by the student, or Haar where the OpenCV build still has it), `camera_path`, `color_scopes`.
- CI installs FFmpeg + numpy/Pillow/OpenCV and runs the media tests on Windows, macOS and Ubuntu (green 2026-10-03).

### Fixed
- `uv.lock` matched the old project name, so `uv sync --locked` failed and numpy/Pillow were not installed (found by the installer smoke test); a unit test now guards it.
- Skill-tree hash (adapter markers) is independent of operating system and line endings.
- POSIX lock treated macOS `EAGAIN` (35) as an unknown error; busy errnos are symbolic now.

## [0.1.2] - 2026-10-02
Lockfile fix. ## [0.1.1] CI-verified lock and hash fixes. ## [0.1.0] First public release (Apache-2.0).

## [Unreleased]

### Added
- Repository hygiene: `.gitignore`, `.gitattributes` (LF everywhere, binary and generated markers), `.editorconfig`.
- `LICENSE` (Apache-2.0, chosen by the author on 2026-10-02), `NOTICE`, `THIRD_PARTY_NOTICES.md`
  (generated block + hand-written section), `licenses.toml` (declared licence per path, fail-closed).
- `release-manifest.json` template (schema, support matrix with unmeasured/untested labels, hash fields filled at build time).
- Deterministic gates in `scripts/`: skill checks, secret scan, private-path/client-name scan, bill of materials with
  blocked-component gating, agent-adapter generation with package parity, SYSTEM.md / TOOLS.md generators, link and
  step-id checks, workflow policy check, dry-run release builder with update/rollback plan, and `run_all_checks.py`.
- `tests/evals/run_trigger_evals.py`: deterministic dry run of every skill's trigger evals; reports `model_eval: not_run`;
  the model lane is a stub that refuses to run without `--approved-by-owner` and a budget cap (default 60).
- GitHub Actions: deterministic CPU lane on Windows, macOS and Ubuntu with least-privilege permissions; a disabled,
  manual, approval-gated model-eval workflow. Action pins are placeholders marked `TODO pin to reviewed commit`
  (they could not be verified offline) and a release build refuses to proceed until they are real commit SHAs.

### Known limits
- No skill has been evaluated with a model (decision default Q4); only deterministic checks exist.
- CI has not run on a hosted runner yet; only the local Windows run of the unit tests is evidenced.
