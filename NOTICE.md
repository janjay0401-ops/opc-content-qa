# Attribution & Notices

`opc-content-qa` builds upon and synthesizes ideas, frameworks, and methodologies from the following works. In accordance with **CC BY-NC 4.0** and open-source best practices, all upstream sources and modifications are credited below.

## Upstream Sources & Adaptations

1. **Tuan Le — *A Masterclass On The Cognitive Biases Behind Creating Cult-like Fans***
   - Source: <https://x.com/tuanle/status/2128215753988165962>
   - Adapted concepts: The 8 cognitive biases framework (Negativity Bias, Framing Effect, Halo Effect, Labor Illusion, Pratfall Effect, Von Restorff Effect / Name Test, In-Group Bias, IKEA Effect) operationalized into a 0–5 weighted QA rubric in `references/cognitive-bias-rubric.md`.

2. **Jamailar/high-retention-video-script** (deriving from **dontbesilent2025/dbskill**, CC BY-NC 4.0)
   - Adapted concepts: Viewer-Job Architecture Gate, HKRR rotation & 12-point stimulus clock, 3-pass line-by-line drop-off audit, and anti-AI voice / creator-fingerprint diagnostics in `references/retention-and-voice-audit.md`.
   - Modifications made: Integrated with goal-weighted scoring (`Mode 1/2/3`), added `<= 20s` micro-pacing adaptation for short-form / AI demo clips, sonic/audio pacing checks, and mapped failures directly to fatal red lines (`RL-7`).

3. **PostPlusAI/hook-skills** (`routing/hook-design`, `qa/prompt-preflight-qa`)
   - Adapted concepts: 6 hook mechanisms (`boldClaim`, `questionGap`, `proofFirst`, `painRecognition`, `patternInterrupt`, `socialOrIdentityStake`) and product reveal timing rules in `references/cognitive-bias-rubric.md` and `RL-6`.

4. **coreyhaines31/marketingskills** (`skills/marketing-psychology`)
   - Adapted concepts: BJ Fogg Behavior Model (`B = MAP`), Activation Energy, Peak-End Rule, and Curse of Knowledge checks applied to low-friction ending CTAs and script readability.

5. **Insightful-Pipe/content-creative-skills** (`skills/ad-creative-scorer`)
   - Adapted concepts: Evidence-based `Unknown != Pass` rule, feed UI safe-zone inspection, and Top 3 highest-leverage edits prioritization.

## Original Contributions in `opc-content-qa`

- Unified 4-format / 5-step QA protocol (`SKILL.md`) covering Text/Scripts, Storyboards, Finished Videos (local & online), and Image-Text Carousel Notes.
- Pre-Flight Audit vs. Post-Publish Forensic Audit (engagement-ratio & comment forensics) workflows (`references/stage-checklists.md`).
- Physical video & audio inspection utility (`scripts/inspect_video.py`) powered by `ffprobe`/`ffmpeg` with loudness/clipping checks, `0–2s` frame extraction, platform aspect-ratio warnings, 9:16 safe-zone overlays, and 3:4 center-crop guides.
- Multi-platform compliance & pinned-comment funnel guidelines (`references/platform-compliance-and-funnel.md`).
- OPC low-cost production feasibility (`L1/L2/L3`) & analytics drop-off attribution (`references/opc-feasibility-and-analytics.md`).
- Image-text carousel checklist & `P1` scroll-stop thumbnail rules (`references/image-carousel-checklist.md`).
