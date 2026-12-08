# Prior-Art Research: Video Prompt Engineering & HappyWan

> Date: 2026-12-07 | Author: Qiaomu

## 1. Reference Repositories & Guides Studied

1. **`ZeroLu/awesome-seedance` & `ZeroLu/awesome-seedance-2.5`**
   - *Takeaway*: Director's Brief structure (`Global Style -> Subject & Scene -> Non-overlapping Timeline -> Camera -> Audio`), explicit ending states per beat.
   - *Action*: **Adapt** — adopted non-overlapping timestamp blocks and explicit ending states for HappyWan's 2–45s timeline.
2. **`ai9app/AI-Cinematic-Prompt-Director`**
   - *Takeaway*: 250-term cinematography dictionary covering camera mounts, lens mechanics, FoV control, and anti-drift constraints.
   - *Action*: **Adapt** — distilled high-impact action camera terms (`ECU to pull-back`, `Low-angle 360° orbital`, `Whip-pan`, `Tight OTS dive`, `35mm anamorphic`, `zero plastic CGI look`) into `references/cinematic-camera-glossary.md`.
3. **`ofoxai/awesome-ai-video-prompts` & `ai-boost/awesome-image-video-prompts`**
   - *Takeaway*: Real production pairs of prompts + parameters + outputs for Wan 3.0 / Seedance 2.5, proving that concrete physical verbs and foley cues outperform abstract quality adjectives.
   - *Action*: **Keep** — standardized synchronized foley cues (`"CLANG!"`, `shattering glass`, `thudding melons`) in every template.
4. **`YouMind-OpenLab/awesome-seedance-2-prompts`**
   - *Takeaway*: Character consistency patterns across multi-scene action sequences.
   - *Action*: **Adapt** — combined with HappyWan's live contract (prop lifecycle closure, fixed cast count, strict IP/moderation safe equivalents).
5. **HappyWan Official Live Contract & Sample Deconstruction (45s Cyber-Wuxia One-Take)**
   - *Takeaway*: 5-act spatial trajectory (`calm opening -> ground 360° prop-fu -> vertical beam/catwalk ascension -> window-crash transition -> sunlit market scatter & punchline`) sustains 45s coherence without cuts.
   - *Action*: **Invent** — formalized the 5-Act 45s One-Take Pattern + Jackie Chan Prop-Fu formula + IP-safe visual substitution table.

## 2. Deliberate Rejections

- **Rejected**: Keyword-spam templates (`8k, masterpiece, ultra-detailed, trending on artstation`) — degrades motion physics in Wan/HappyWan models.
- **Rejected**: Mixing `first_frame/last_frame` with `reference_image` or routing video-editing/extension tasks to HappyWan — explicitly forbidden by HappyWan's live contract.

## 3. Highlights & Evidence Classification

- **Design Advantage**: Prop-lifecycle closure rule & fixed cast-count rule directly prevent disappearing props and crowd hallucination in 45s takes.
- **Validated Advantage**: 5-Act 45s spatial trajectory was directly observed and reverse-engineered from HappyWan's official 45s cyber-wuxia showcase video.
- **Hypothesis**: Adding explicit per-beat camera switches (`ECU -> Orbital -> Whip-pan -> OTS dive -> Lateral pan`) improves dynamic energy over a single global tracking instruction (pending final render inspection of task `#763677`).
