[English](./README_EN.md) | [中文](./README.md)

# OPC Content QA — Professor-Level Content QA Skill for Solo Creators

> An evidence-based, professor-level Content QA Skill for One-Person Company (OPC) creators and solo founders. Audits **scripts, storyboards, finished videos (local `.mp4`/`.mov` & online URLs), and image-text carousels** across cognitive psychology, retention pacing, anti-AI voice, UI safe zones, multi-platform compliance, and low-cost OPC production feasibility.

**`opc-content-qa`** fuses **8 cult-fan cognitive biases** (inspired by Tuan Le), **HKRR & 12-point retention clock + anti-AI voice audits**, **6 hook mechanisms & product reveal timing**, **feed UI safe-zone inspection**, **6-platform compliance & pinned-comment funnel guardrails**, and **OPC production feasibility + analytics drop-off attribution** into a single evidence-first QA pipeline.

---

## Visual & Audit Preview

<table>
  <tr>
    <td width="270" align="center" valign="top">
      <img src="./assets/demo-safezone-check.png" width="240" alt="9:16 Feed UI Safe-Zone Check Demo" />
      <br />
      <sub>Auto-generated 9:16 UI safe-zone overlay by <code>inspect_video.py</code> (Red: top 14% / bottom 35% UI occlusion; Orange: right 15% action bar; Green: safe zone)</sub>
    </td>
    <td valign="top">
      <strong>Sample Pre-Flight Audit Output (Script / Cut)</strong>
      <ul>
        <li><strong>Verdict</strong>: <code>C (33/100, Provisional)</code> — triggers <code>RL-3 Zero-Proof Opening</code>, <code>RL-4 Failed Name Test</code>, and <code>RL-7 AI Slop</code></li>
        <li><strong>Top 1 Edit</strong>: Cut the 20s preamble and defensive disclaimers; lead `0-2s` with concrete written or screen-recorded proof</li>
        <li><strong>Top 2 Voice &amp; Pacing</strong>: Strip "not X, but Y" boilerplate and bloated 50-word clauses; enforce breathable lines and real creator fingerprints</li>
        <li><strong>Top 3 Safe Zone &amp; Compliance</strong>: Lift bottom captions out of the red UI zone into the green box; replace risky redirect/superlative phrasing with a compliant pinned-comment poll</li>
      </ul>
    </td>
  </tr>
</table>

---

## What It Audits

1. **4 Content Formats**
   - **A. Text / Spoken Scripts**: titles, cover copy, opening hooks, talking-head scripts, and long-form drafts.
   - **B. Storyboards / Shotlists**: framing, duration pacing, visual-verbal sync, and `L1/L2/L3` solo-creator feasibility.
   - **C. Finished Videos (Local & Online)**: invokes `./scripts/inspect_video.py` to extract `0.0s-2.0s` high-frequency opening frames, separate `audio.mp3` (with `volumedetect` silence & clipping checks), render 9:16 UI safe-zone overlays or 3:4 center-crop alerts, and compile a contact sheet so the agent visually and sonically inspects the cut. Online links combine sampled frames/captions with comment forensics.
   - **D. Image-Text Carousels**: inspects `P1` dual-column thumbnail legibility (`<= 7-9` CJK chars or tight punchy headline, complementary cover vs. title), `P1 -> Pn` swipe tension, and visual-vs-caption division of labor.
2. **Pre-Flight vs. Post-Publish Forensic Modes**
   - **Pre-Flight Audit**: evaluates unpublished drafts/cuts under a strict zero-follower cold-start lens.
   - **Post-Publish Forensics**: decomposes bookmark-to-like and share-to-like ratios, runs top-comment forensics to pinpoint missing explanations, and isolates "big-account halo" privileges that solo creators should not blindly copy.
3. **Evidence-First & High-Leverage Rules**
   - **`Unknown != Pass`**: any visual or audio dimension not directly inspected must be labeled `Unknown`, never guessed as passing.
   - **7 Fatal Red Lines (`RL-1` to `RL-7`)**: Pratfall Before Proof, Clickbait Mismatch, Zero-Proof Opening, Failed Name Test (interchangeable with competitors), Invisible Labor / High-Friction CTA, Premature Product Reveal, and AI Slop / Zero Fingerprints — any trigger drops the verdict to **C**.
   - **Top 3 Highest-Leverage Edits + Drop-in Rewrites**: prioritizes the 3 changes with the largest retention/score gain and provides ready-to-paste titles, `0-2s` hooks/shotlists, and compliant pinned-comment templates.

---

## Installation & Prerequisites

### 1. Requirements
- **Text / Storyboard / Image-Carousel QA**: zero external dependencies; works in any Agent supporting `SKILL.md`.
- **Local Video Frame & Audio Inspection (`scripts/inspect_video.py`)**: requires:
  - `python3` (3.10+)
  - `ffmpeg` and `ffprobe` (`brew install ffmpeg` on macOS; `sudo apt install ffmpeg` on Ubuntu/Debian)

### 2. Install

**Option 1: Clone into your global Skills directory (Antigravity / Codex / OpenClaw / Claude Code)**

```bash
# Antigravity / Codex / generic .agents directory
git clone https://github.com/janjay0401-ops/opc-content-qa.git ~/.agents/skills/opc-content-qa

# Claude Code
git clone https://github.com/janjay0401-ops/opc-content-qa.git ~/.claude/skills/opc-content-qa
```

**Option 2: Install via `skills` CLI**

```bash
npx skills add janjay0401-ops/opc-content-qa
```

---

## Quick Usage

### Trigger in Conversation
Send a draft, storyboard, carousel images, local video path, or URL to your AI Agent with prompts such as:

- `"Run opc-content-qa on this script for TikTok/Douyin focused on reach (Mode 1)."`
- `"Audit this shotlist: check if the opening triggers ad immunity or includes shots too expensive for one person."`
- `"Inspect demo.mp4 with opc-content-qa for Xiaohongshu pre-flight QA and give me the Top 3 edits."`
- `"Review these 6 carousel slides (P1-P6) for thumbnail scroll-stop legibility and swipe pacing."`
- `"Do a post-publish forensic breakdown of this viral video and tell me what a solo creator should NOT copy."`

> Tip: Fill out [brand-context-template.md](./references/brand-context-template.md) and pass it along with your request to sharpen the **Name Test**, **in-group terminology**, and **creator voice fingerprints**.

### Standalone Video Inspection Script

```bash
cd ~/.agents/skills/opc-content-qa
python3 ./scripts/inspect_video.py "/path/to/video.mp4" --platform youtube
```

Supported `--platform` values: `xhs`, `douyin`, `channels`, `bilibili`, `tiktok`, `youtube`, `general`.

Outputs JSON metadata plus inspection artifacts:
- `audio.mp3` (capped at 120s) + `mean_volume_db` / `max_volume_db` / `likely_silent` / `clipping_risk`
- `open_0_0.0s.png` through `open_4_2.0s.png` (`0-2s` opening frames)
- `opening_safezone_check.png` (9:16 UI safe-zone overlay for vertical cuts, or 3:4 center-crop & bar warning for horizontal/square cuts)
- `body_00_*.png` + `contact_sheet.png` (evenly sampled body/ending grid)

---

## Repository Structure

```text
opc-content-qa/
├── SKILL.md                                     # Core 5-step QA protocol & 7 fatal red lines
├── README.md                                    # Chinese documentation
├── README_EN.md                                 # English documentation
├── LICENSE                                      # CC BY-NC 4.0 license
├── NOTICE.md                                    # Upstream attributions & adaptation notes
├── .gitignore
├── assets/
│   └── demo-safezone-check.png                  # Sample 9:16 UI safe-zone check output
├── references/
│   ├── cognitive-bias-rubric.md                 # 8 cognitive biases, 6 hook mechanisms, conversion psychology
│   ├── retention-and-voice-audit.md             # Viewer-Job fit, HKRR & 12-point clock / <=20s pacing, anti-AI audit
│   ├── stage-checklists.md                      # Mode 1/2/3 matrix, 7 red lines, S/A/B/C rubric, checklists A-E
│   ├── image-carousel-checklist.md              # Carousel P1 scroll-stop test, swipe pacing, visual/caption split
│   ├── platform-compliance-and-funnel.md        # 6-platform compliance rules, AIGC disclosures, safe funnel templates
│   ├── opc-feasibility-and-analytics.md         # L1/L2/L3 solo production workarounds & analytics drop-off map
│   └── brand-context-template.md                # Optional brand positioning & creator fingerprint template
└── scripts/
    └── inspect_video.py                         # ffprobe/ffmpeg frame, audio & safe-zone inspection script
```

---

## License & Attribution

- Released under **CC BY-NC 4.0 (Attribution-NonCommercial 4.0 International)** — see [LICENSE](./LICENSE).
- Synthesizes and adapts ideas from Tuan Le, `Jamailar/high-retention-video-script` (`dontbesilent2025/dbskill`), `PostPlusAI/hook-skills`, `coreyhaines31/marketingskills`, and `Insightful-Pipe/content-creative-skills` — full credits and adaptation details are documented in [NOTICE.md](./NOTICE.md).
