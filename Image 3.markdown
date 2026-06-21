# Design System Strategy: The Curated Vitality

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Digital Sanctuary."** Unlike standard utility apps that feel like spreadsheets, this system treats data and health metrics as precious artifacts. It is inspired by the premium, editorial feel of high-end fitness journals and the airy, light-filled architecture of a modern wellness center.

To break the "template" look, we move away from rigid, boxy grids in favor of **intentional asymmetry** and **breathable composition**. Elements should feel organic—resting on the screen with a soft weight rather than being pinned to a hard-line grid. By using hyper-rounded corners (`rounded-2xl` to `rounded-3xl`) and exaggerated white space, we create a signature experience that feels human, approachable, and expensive.

---

## 2. Colors & Surface Logic
This system moves beyond flat color application to a philosophy of **Tonal Luminance.** We treat the screen as a light source, where depth is created by how much "light" a surface reflects.

### The "No-Line" Rule
**Strict Mandate:** Designers are prohibited from using 1px solid borders for sectioning or containment. 
Structure must be defined through:
- **Tonal Shifts:** Placing a `surface_container_lowest` card on a `surface_container_low` background.
- **Negative Space:** Using the spacing scale to create psychological boundaries.
- **Soft Shadows:** Using light to lift an element rather than a line to cage it.

### Surface Hierarchy & Nesting
Treat the UI as layered sheets of fine vellum. 
- **Base Layer:** `background` (#f9f9fb) or `surface`.
- **Secondary Content Areas:** `surface_container_low`.
- **Primary Interactive Cards:** `surface_container_lowest` (Pure White #ffffff).
- **Nested Detail:** To highlight a specific metric inside a card, use `surface_container_high` for a subtle "inset" look.

### The "Glass & Gradient" Rule
To inject "soul" into the interface:
- **Floating Navigation:** Use `surface` colors at 80% opacity with a `20px` backdrop-blur.
- **Hero CTAs:** Instead of flat `primary`, use a subtle linear gradient from `primary` (#0058bc) to `primary_container` (#0070eb) at a 135-degree angle. This mimics the slight luster of a physical screen or high-tech fabric.

---

## 3. Typography: Editorial Authority
We utilize the **Inter** stack (as a high-end web equivalent to San Francisco) to drive a sophisticated hierarchy.

*   **Display & Headlines:** Used for "Momentum Moments" (e.g., "Your Daily Progress"). Use `display-lg` with a tight tracking (-0.02em) and `font-weight: 700`. These should be high-contrast against the soft backgrounds.
*   **Titles:** `title-lg` should be used for card headers. They act as the "anchor" for the eye.
*   **The Muted Secondary:** Use `on_surface_variant` for all helper text and labels. This creates a soft, low-friction reading experience that allows the primary numbers (metrics) to pop.
*   **Numerical Data:** Always use tabular lining for numbers in health metrics to ensure alignment and a "precision-tooled" feel.

---

## 4. Elevation & Depth
We eschew the heavy shadows of the 2010s for **Ambient Occlusion.**

*   **The Layering Principle:** Depth is achieved by stacking. A `surface_container_lowest` card should sit atop a `surface` background. The 2-step jump in the container scale provides enough contrast for the human eye to perceive depth without a single drop shadow.
*   **Ambient Shadows:** If an element must float (like a bottom sheet or a floating action button), use a shadow with a blur radius of `40px`, a Y-offset of `12px`, and a color of `on_surface` at only `4%` opacity. It should feel like a "haze" rather than a shadow.
*   **The "Ghost Border" Fallback:** In high-sunlight or accessibility-critical views, use the `outline_variant` token at `15%` opacity. This provides a "suggestion" of an edge without breaking the "No-Line" rule.

---

## 5. Components

### Buttons
- **Primary:** High-gloss. Gradient of `primary` to `primary_container`. Corner radius: `full`. No border.
- **Secondary:** `surface_container_high` background with `primary` text. This feels integrated into the page rather than floating on top.
- **Tertiary:** Purely text-based using `primary` color, with a larger hit-state (padding) than the text itself.

### Cards & Lists
- **The "No-Divider" Mandate:** Lists must never use horizontal lines. Separate list items using 8px of vertical space or by wrapping each item in a `surface_container_low` rounded box.
- **Interactive Cards:** Use `rounded-xl` (2rem) for large containers. On press, the card should scale down slightly (to 98%) rather than changing color.

### Inputs & Controls
- **Segmented Controls:** A pill-shaped `surface_container_high` track with a `surface_container_lowest` (white) active thumb. This is the quintessential Apple-style interaction.
- **Text Inputs:** Use a "minimalist-inset" style. A `surface_container_low` background with no border. On focus, the background transitions to `surface_container_lowest` with a subtle `primary` ghost-border (10% opacity).

### Specialized Health Components
- **Progress Rings:** Use `primary` for the active track and `surface_container_highest` for the empty track. Use a round cap for the stroke to match the system's "Super-rounded" geometry.
- **Metric Micro-Cards:** Small, `surface_container_lowest` squares used for data like "Heart Rate" or "Steps," featuring a `primary_fixed` icon in the top left.

---

## 6. Do's and Don'ts

### Do
- **DO** use white space as a functional element. If a screen feels "empty," it’s likely working well.
- **DO** use `rounded-xl` (2rem) for cards. The "super-radius" is what gives the system its premium, friendly feel.
- **DO** use asymmetric layouts for hero sections (e.g., a large headline on the left with a floating metric card overlapping the edge of a background gradient).

### Don't
- **DON'T** use black (#000000) for text. Use `on_surface` (#1a1c1d). Pure black is too aggressive for this "Sanctuary" aesthetic.
- **DON'T** use 1px dividers. If you feel you need a line, use a 4px gap of background color instead.
- **DON'T** use standard "Material" elevation. No "Card Shadows" that look like they are hovering inches off the screen. Keep everything "Low-Profile."

---

## 7. Token Reference Summary

| Token | Value | Role |
| :--- | :--- | :--- |
| **Primary** | #0058bc | Hero actions, active progress, branding. |
| **Surface** | #f9f9fb | The main canvas/background. |
| **Surface Lowest** | #ffffff | Elevated cards, buttons, high-lighted items. |
| **Surface High** | #e8e8ea | Segmented control tracks, inset elements. |
| **Radius-XL** | 2rem (32px) | Main content containers and cards. |
| **Radius-Full** | 9999px | Buttons, chips, and search bars. |