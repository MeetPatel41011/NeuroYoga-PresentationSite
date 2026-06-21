# Gemini CLI Prompt: NeuroYoga Scroll-Driven Architecture

## Context
I have a React app (App.tsx) with Framer Motion animations showing a NeuroYoga on-device AI pipeline. Currently, it displays 5 sections sequentially on the page. I want to transform it into a full-page scroll experience where:

1. **First Page (Hero)**: Shows the main heading "NeuroYoga. An on-device AI pipeline that predicts the perfect yoga schedule based exactly on what your body needs—powered by smartwatch biometrics."

2. **Second Page (Philosophy)**: Shows the quote "100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture."

The remaining sections (Pipeline, Architecture Grid, Footer) should follow naturally after these two scroll-driven hero pages.

---

## Requirements

### 1. **Scroll Mechanism**
- Implement full-viewport scroll snapping between sections
- First scroll triggers transition from Page 1 (Hero) to Page 2 (Philosophy)
- Support both mouse wheel and touch/trackpad scrolling
- Add smooth easing (cubic-bezier or Framer Motion)
- Maintain responsive behavior on mobile devices

### 2. **Visual Styling for Scroll Pages**
- **Page 1**: 
  - Background gradient: `linear-gradient(135deg, rgba(245, 167, 107, 0.95) 0%, rgba(220, 113, 76, 0.95) 100%)`
  - Text: Large serif italic headline (current `text-[10rem]` is good)
  - Subtext: Clean sans-serif, lighter weight
  - Add subtle floating animated background elements (optional: circles with `mix-blend-mode: screen`)
  - Diagonal clip-path on bottom: `clip-path: polygon(0 0, 100% 0, 100% 85%, 0 100%)`

- **Page 2**:
  - Background gradient: `linear-gradient(135deg, rgba(210, 140, 90, 0.95) 0%, rgba(180, 100, 60, 0.95) 100%)`
  - Same text styling as Page 1
  - Diagonal clip-path on top: `clip-path: polygon(0 15%, 100% 0, 100% 100%, 0 100%)`
  - Floating background element moving in opposite direction

### 3. **Animation Transitions**
- As user scrolls down:
  - Page 1 fades out and translates up slightly (opacity from 1 to 0, translateY -30px)
  - Page 2 fades in and translates from below (opacity from 0 to 1, translateY from +30px to 0)
- Animation should be smooth and proportional to scroll distance (not snap-based)
- Include subtle drop shadows on text for readability

### 4. **Scroll Indicator**
- Add animated scroll wheel indicator at bottom of Page 1
- Shows scrolling is available
- Includes animated dot moving within the wheel
- Pulses and fades after user starts scrolling (auto-hide)
- Text: "Scroll"

### 5. **Preserved Functionality**
- After Page 2, keep all existing sections intact:
  - Section 3: Pipeline visualization with InputHub, StateDetection, etc.
  - Section 4: OfflineArchitectureGrid
  - Section 5: Footer
- Ensure these sections scroll naturally after the hero scroll sections
- Keep all Framer Motion animations and logic in components

### 6. **Code Structure**
- Use React hooks (useState, useEffect, useRef) for scroll detection
- Implement scroll listener with passive event handling
- Add `preventDefault()` for wheel events to enable manual scroll control
- Store scroll progress in state/ref to drive animations
- Use Framer Motion's `motion.div` with `style` props for smooth animations
- Maintain all existing Tailwind classes

### 7. **Responsive Design**
- Mobile: Ensure touch events work smoothly
- Tablet: Maintain proportional spacing and text sizes
- Desktop: Optimize for larger screens
- Test scroll performance (use `will-change` CSS hints if needed)

### 8. **Edge Cases**
- Handle rapid scrolling without breaking animations
- Prevent content overlap during transitions
- Ensure proper z-index layering (Page 1 z-index: 2, Page 2 z-index: 1)
- Lock scroll during initial page load if needed
- Support keyboard navigation (arrow keys?) - optional but nice

---

## Specific Code Changes

### New Component: ScrollContainer
Create a wrapper component that:
1. Manages scroll state (currentScroll: number, maxScroll: window.innerHeight)
2. Listens to wheel and touch events
3. Calculates scroll percentage (0 to 1)
4. Passes animation values to child pages

### Modify Hero Section (Section 1)
- Wrap in a full-viewport `<div>` with `height: 100vh`
- Add Page 1 background and styling
- Add scroll indicator
- Keep existing content

### Create Philosophy Section (Section 2)
- Already exists in your code
- Wrap in full-viewport `<div>` with Page 2 styling
- Position absolutely for scroll transitions
- Start with opacity: 0, translateY: 30px

### Merge Pipeline Section
- After Page 2 transitions are complete, Pipeline section becomes visible
- No special scroll-snap behavior needed
- Normal page scroll resumes

---

## Technical Stack to Use
- **React 18+** with hooks
- **Framer Motion** (v10+) for animations
- **Tailwind CSS** for styling
- **TypeScript** (maintain type safety)
- Avoid external scroll libraries (Lenis, Locomotive, etc.) - use native JavaScript

---

## Testing Checklist
- [ ] Scroll down on Page 1 → Page 2 transitions smoothly
- [ ] Scroll up on Page 2 → back to Page 1
- [ ] Text remains readable throughout transition
- [ ] Mobile touch scrolling works
- [ ] Desktop mouse wheel scrolling works
- [ ] Pipeline section appears after Page 2
- [ ] All existing animations still work
- [ ] Performance: smooth 60fps (no jank)
- [ ] Scroll indicator appears and disappears appropriately
- [ ] Responsive on mobile, tablet, desktop

---

## Additional Notes
- Keep the dark theme (`bg-[#09090b]`, `text-white`)
- Maintain color accent (`#FF2D55`) for interactive elements if used
- Consider `prefers-reduced-motion` for accessibility
- The scroll experience should feel premium and effortless
- No bounce/elastic effects - smooth easing curves only

---

## Desired Output
Provide:
1. **Updated App.tsx** with scroll container logic and modified sections
2. **New CSS file** (if needed) for scroll-specific styles, or inline Tailwind
3. **Brief comments** explaining the scroll detection and animation logic
4. **Export** ready to use immediately with existing dependencies

---

## Command to Execute in Gemini CLI

```bash
gemini --model=gemini-2.0-flash-exp \
--config=/path/to/config.json \
< GEMINI_PROMPT.md
```

Or direct API call with context files:
```bash
gemini prompt:
"Transform the provided React App.tsx to include a full-page scroll experience as specified in the prompt above. Maintain all existing functionality and styling. Provide the updated App.tsx and any new CSS needed."
```
