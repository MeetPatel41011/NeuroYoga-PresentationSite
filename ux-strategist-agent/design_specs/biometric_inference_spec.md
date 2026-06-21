# Design Specification: On-Device AI Biometric Inference
**Project:** HealthApp Core - AI Integration
**Status:** Final
**Architect:** root_agent

## 1. UX Vision & Rationale (The "Why")
Biometric data processing is inherently sensitive. High-speed "spinning" animations or jarring transitions can trigger user anxiety, especially in a health context. 

*   **Cognitive Load Management:** Since the processing takes 2-3 seconds, we avoid standard "loaders." Instead, we use a "Active Analysis" state that mimics a breathing rhythm. This transforms a technical delay into a reassuring moment of "careful consideration" by the AI.
*   **Contextual Integrity:** We use an expandable card pattern to keep the user grounded in their current view while the "On-Device" badge provides privacy reassurance (data sovereignty).
*   **Calm UI Philosophy:** Using a palette rooted in desaturated greens and soft slates to lower visual stress and improve focus on the health metrics.

---

## 2. Component Patterns (The "What")

### 2.1 The Inference Container
A specialized card component that handles the transition from "Data Input" to "Insight."
- **States:** `Idle`, `Analyzing`, `Resolved`, `Error`.
- **Requirements:** Must support "On-Device" privacy labeling to build user trust.

### 2.2 The "Pulse" Progress Indicator
Instead of a circular spinner, a linear, soft-glow pulse that spans the width of the container.
- **Why:** Linear progress is perceived as more predictable and less "frantic" than a spinning object.

### 2.3 Async Data Reveal
Once inference is complete, the data should not "pop" in. It must use a staggered fade-in (150ms delay between items).
- **Why:** Staggering allows the eye to track the appearance of new information without being overwhelmed.

---

## 3. Implementation Tokens (The "How")

### 3.1 Color Palette (Low-Visual-Stress)
Mapping to Tailwind CSS classes:
| Token | Value (Hex) | Tailwind Equivalent | Role |
| :--- | :--- | :--- | :--- |
| `surface-primary` | #F8FAFC | `bg-slate-50` | Main background |
| `surface-card` | #FFFFFF | `bg-white` | Inference container |
| `accent-serenity` | #86EFAC | `bg-green-300` | Processing pulse (soft green) |
| `text-primary` | #1E293B | `text-slate-800` | Headers / High emphasis |
| `text-secondary` | #64748B | `text-slate-500` | Captions / Privacy labels |
| `status-secure` | #0F172A | `bg-slate-900` | "On-Device" badge background |

### 3.2 Typography & Hierarchy
| Token | Size | Weight | Line Height |
| :--- | :--- | :--- | :--- |
| `heading-insight` | 1.25rem | 600 | 1.5 |
| `body-metric` | 1rem | 400 | 1.6 |
| `label-privacy` | 0.75rem | 700 (Uppercase) | 1.2 |

### 3.3 Motion & Interaction
- **Pulse Animation:** `animate-pulse` (Tailwind) modified to `duration: 2500ms` to match the 2-3s inference window.
- **Transition:** `ease-in-out`, `duration-500` for the reveal.

---

## 4. State Modeling & Logic

### 4.1 State: Analyzing (2-3 Seconds)
1.  **UI Change:** The Inference Container background shifts to a very subtle `bg-slate-50` pulse.
2.  **Labeling:** "Analyzing biometrics securely on-device..."
3.  **Accessibility:** `aria-busy="true"`, `aria-live="polite"`.

### 4.2 State: Resolved
1.  **UI Change:** Container expands vertically to fit metrics.
2.  **Animation:** Results fade in from `opacity-0` to `opacity-100` over 300ms.
3.  **Haptic (Mobile):** Single light tap haptic feedback on completion.

### 4.3 State: Error (Recovery Path)
1.  **Rationale:** If inference fails (e.g., sensor disconnect), do not use red "Alert" colors. Use `text-slate-600` with a "Retry" button.
2.  **Copy:** "We couldn't finalize the analysis. Please ensure your sensor is active and try again."

---

## 5. WCAG & Accessibility Rules
- **Contrast:** Ensure all text-on-background combinations meet **AA (4.5:1)** at minimum.
- **Motion Reduction:** Respect `prefers-reduced-motion`. If enabled, replace the Pulse animation with a static "Processing..." text string.
- **Screen Readers:** The "On-Device" badge must be explicitly announced as "Privacy Mode: Data is processed locally and never leaves your device."

---

## 6. Feedback for Engineer Agent
> "When implementing the transition between the `Analyzing` and `Resolved` states, ensure you use a container-query or a smooth height transition. Do not allow the UI to 'jump' when the data appears. If the inference is faster than 2 seconds, hold the 'Analyzing' state for a minimum of 1.5 seconds to ensure the user perceives the 'effort' of the AI."
