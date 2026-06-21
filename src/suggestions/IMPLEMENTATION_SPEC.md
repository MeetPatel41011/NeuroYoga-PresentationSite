# NeuroYoga Scroll Implementation Specification

## Overview
Transform the existing NeuroYoga React app from a traditional multi-section layout to a full-page scroll experience between the Hero and Philosophy sections, then seamlessly continue into the Pipeline visualization.

---

## Section-by-Section Breakdown

### SECTION 1: Hero (Page 1) → Scroll Screen 1

**Current Code (Lines 338-346):**
```tsx
<section className="min-h-screen flex flex-col items-center justify-center py-20" id="section-1">
  <div className="container mx-auto px-8 max-w-6xl text-center flex flex-col items-center">
    <h1 className="font-serif italic text-6xl md:text-[10rem] leading-[0.9] font-medium tracking-tight mb-8 drop-shadow-sm text-white">NeuroYoga.</h1>
    <p className="font-sans text-lg md:text-2xl text-slate-300 font-light tracking-wide max-w-3xl leading-relaxed">
      An on-device AI pipeline that predicts the perfect yoga schedule based exactly on what your body needs—powered by smartwatch biometrics.
    </p>
  </div>
</section>
```

**Changes Needed:**

1. **Replace `min-h-screen` with `h-screen`** → Full viewport height, no scroll within
2. **Add position absolute** → Position it in scroll container
3. **Add new background** → `bg-gradient-to-br from-[rgba(245,167,107,0.95)] to-[rgba(220,113,76,0.95)]`
4. **Add clip-path** → `clip-path: polygon(0 0, 100% 0, 100% 85%, 0 100%)`
5. **Add Framer Motion wrapper** → `motion.div` with opacity and translateY
6. **Remove `py-20` padding** → Already centered with flexbox
7. **Add scroll indicator** → New component at bottom showing "Scroll"

**New Structure:**
```tsx
<motion.div
  className="h-screen w-full absolute top-0 left-0 bg-gradient-to-br from-[rgba(245,167,107,0.95)] to-[rgba(220,113,76,0.95)]"
  style={{ clipPath: "polygon(0 0, 100% 0, 100% 85%, 0 100%)" }}
  animate={{ opacity: pageOpacity1, y: pageY1 }}
  transition={{ duration: 0.3, ease: "easeOut" }}
  id="section-1"
>
  {/* Existing hero content */}
  
  {/* Scroll indicator at bottom */}
  <div className="absolute bottom-8 left-1/2 transform -translate-x-1/2">
    {/* Animated scroll wheel */}
  </div>
</motion.div>
```

**New values that change:**
- `pageOpacity1`: Starts at 1, goes to 0 as scroll progresses
- `pageY1`: Starts at 0, goes to -30px as scroll progresses
- Calculated from: `scrollProgress = currentScroll / window.innerHeight`

---

### SECTION 2: Philosophy (Page 2) → Scroll Screen 2

**Current Code (Lines 348-357):**
```tsx
<section className="min-h-screen flex flex-col items-center justify-center py-20" id="section-2">
  <div className="container mx-auto px-8 md:px-24">
    <div className="max-w-5xl mx-auto text-center">
      <h2 className="font-sans text-3xl md:text-[3.5rem] leading-tight font-bold italic text-white drop-shadow-sm">
        "100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture."
      </h2>
    </div>
  </div>
</section>
```

**Changes Needed:**

1. **Replace `min-h-screen` with `h-screen`** → Full viewport height
2. **Add position absolute** → Position at `top: 0` initially, relative to scroll container
3. **Add new background** → `bg-gradient-to-br from-[rgba(210,140,90,0.95)] to-[rgba(180,100,60,0.95)]`
4. **Add clip-path** → `clip-path: polygon(0 15%, 100% 0, 100% 100%, 0 100%)`
5. **Add Framer Motion wrapper** → `motion.div` with opacity and translateY
6. **Change text from h2 to h1 for consistency** → Match Page 1 heading importance
7. **Increase font size** → Match Page 1 visual prominence (text-[3.5rem] → text-[4rem] or similar)

**New Structure:**
```tsx
<motion.div
  className="h-screen w-full absolute top-0 left-0 bg-gradient-to-br from-[rgba(210,140,90,0.95)] to-[rgba(180,100,60,0.95)]"
  style={{ clipPath: "polygon(0 15%, 100% 0, 100% 100%, 0 100%)" }}
  animate={{ opacity: pageOpacity2, y: pageY2 }}
  transition={{ duration: 0.3, ease: "easeOut" }}
  id="section-2"
>
  <div className="h-screen flex flex-col items-center justify-center">
    <div className="container mx-auto px-8 md:px-24">
      <div className="max-w-5xl mx-auto text-center">
        <h1 className="font-serif text-3xl md:text-[3.5rem] leading-tight font-bold italic text-white drop-shadow-sm">
          100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture.
        </h1>
      </div>
    </div>
  </div>
</motion.div>
```

**New values that change:**
- `pageOpacity2`: Starts at 0, goes to 1 as scroll progresses
- `pageY2`: Starts at 30px, goes to 0 as scroll progresses
- Calculated from: `scrollProgress = currentScroll / window.innerHeight`
- `pageY2 = (1 - scrollProgress) * 30`
- `pageOpacity2 = scrollProgress`

---

### SECTION 3: Pipeline (Interactive Visualization)

**Current Code (Lines 359-396):**
No changes needed to component logic. Only needs:

1. **Wrap in a container div** → Gets hidden/shown based on scroll progress
2. **Add conditional rendering** → Show only when scrollProgress >= 1
3. **Restore normal scrolling** → After scroll container, content flows naturally

**New Structure:**
```tsx
{scrollProgress >= 1 && (
  <section className="py-16 xl:py-24 border-slate-200/20 w-full flex flex-col items-center overflow-hidden" id="section-3">
    {/* Existing pipeline content unchanged */}
  </section>
)}
```

---

### SECTION 4: Architecture Grid

**Current Code (Lines 398-400):**
No changes needed. Shown after Section 3.

```tsx
{scrollProgress >= 1 && (
  <div id="section-4">
    <OfflineArchitectureGrid />
  </div>
)}
```

---

### SECTION 5: Footer

**Current Code (Lines 402-405):**
No changes needed. Shown after Section 4.

```tsx
{scrollProgress >= 1 && (
  <footer className="py-20 flex flex-col items-center border-t border-slate-200/20" id="section-5">
    <div className="flex items-center gap-2 mb-2 font-bold text-xl"><Activity className="text-[#FF2D55]" />NeuroYoga</div>
    <p className="opacity-60 text-xs font-medium">Built with Apple Health Precision.</p>
  </footer>
)}
```

---

## New Hook/Logic: useScrollProgress

**Location:** Add before App component or in a separate hooks file

```tsx
const useScrollProgress = () => {
  const [scrollProgress, setScrollProgress] = useState(0);
  const containerRef = useRef<HTMLDivElement>(null);
  const [isScrolling, setIsScrolling] = useState(false);

  useEffect(() => {
    let currentScroll = 0;
    const maxScroll = window.innerHeight;

    const handleWheel = (e: WheelEvent) => {
      e.preventDefault();
      currentScroll += e.deltaY;
      currentScroll = Math.max(0, Math.min(currentScroll, maxScroll));
      setScrollProgress(currentScroll / maxScroll);
      setIsScrolling(true);
    };

    const handleTouchMove = (e: TouchEvent) => {
      // Touch scroll handling
    };

    window.addEventListener('wheel', handleWheel, { passive: false });
    window.addEventListener('touchmove', handleTouchMove, { passive: false });

    return () => {
      window.removeEventListener('wheel', handleWheel);
      window.removeEventListener('touchmove', handleTouchMove);
    };
  }, []);

  return { scrollProgress, containerRef, isScrolling };
};
```

---

## Scroll Indicator Component

**New Component: ScrollIndicator**

```tsx
const ScrollIndicator = ({ visible }: { visible: boolean }) => (
  <motion.div
    className="absolute bottom-8 left-1/2 transform -translate-x-1/2 flex flex-col items-center gap-2"
    animate={{ opacity: visible ? 1 : 0 }}
    transition={{ duration: 0.5 }}
    pointerEvents="none"
  >
    <span className="text-white text-sm font-light tracking-widest">Scroll</span>
    <div className="w-6 h-9 border-2 border-white rounded-full flex items-center justify-center relative">
      <motion.div
        className="w-1 h-2 bg-white rounded-full"
        animate={{ y: [0, 8, 0] }}
        transition={{ duration: 2, repeat: Infinity }}
      />
    </div>
  </motion.div>
);
```

---

## Key Animation Values Calculation

```tsx
const scrollProgress = Math.min(currentScroll / window.innerHeight, 1);

// Page 1 (Hero)
const pageOpacity1 = Math.max(1 - scrollProgress * 1.2, 0);
const pageY1 = scrollProgress * -30;

// Page 2 (Philosophy)
const pageOpacity2 = Math.min(scrollProgress * 1.2, 1);
const pageY2 = (1 - scrollProgress) * 30;

// Scroll Indicator
const showScrollIndicator = scrollProgress < 0.3; // Hide after scrolling starts
```

---

## CSS Requirements

### New Tailwind Classes Needed:
- `h-screen` - Replace `min-h-screen` for scroll sections
- `absolute` - Position scroll pages
- `top-0`, `left-0` - Positioning
- `bg-gradient-to-br` - For gradients
- `from-[rgba(...)]`, `to-[rgba(...)]` - Gradient colors
- `drop-shadow-sm` - Text shadow (already exists)
- Custom `clip-path` - Via style prop or Tailwind arbitrary values

### Custom Styles (inline or CSS):
```css
/* Via style prop in Framer Motion: */
style={{
  clipPath: "polygon(0 0, 100% 0, 100% 85%, 0 100%)",
}}

/* Or via Tailwind arbitrary values: */
className="[clip-path:polygon(0_0,100%_0,100%_85%,0_100%)]"
```

---

## Event Handling Details

### Wheel Event:
```tsx
const handleWheel = (e: WheelEvent) => {
  e.preventDefault(); // Critical: prevent default scroll
  currentScroll += e.deltaY;
  currentScroll = Math.max(0, Math.min(currentScroll, maxScroll));
  // Update animation state
};

// Add with { passive: false } because we preventDefault
window.addEventListener('wheel', handleWheel, { passive: false });
```

### Touch Event:
```tsx
let lastTouchY = 0;

const handleTouchStart = (e: TouchEvent) => {
  lastTouchY = e.touches[0].clientY;
};

const handleTouchMove = (e: TouchEvent) => {
  const currentY = e.touches[0].clientY;
  const delta = lastTouchY - currentY;
  currentScroll += delta;
  // Clamp and update
  lastTouchY = currentY;
};
```

---

## Z-Index Layer Order

```
Page 1 Hero: z-2 (on top, fades out)
Page 2 Philosophy: z-1 (below, fades in)
Scroll Indicator: z-15 (on top of pages, interactive feedback)
Pipeline Section: z-0 (normal flow after scroll)
```

---

## Performance Optimization

1. **Use `useCallback` for event handlers** → Prevent re-renders
2. **Throttle scroll events** → Only update on 16ms intervals (60fps)
3. **Use `will-change: transform, opacity`** → Hint to browser
4. **Avoid layout thrashing** → Don't read layout during scroll
5. **Consider `transform` over `top/left`** → GPU acceleration

```tsx
const throttledScroll = useCallback(
  throttle((scroll: number) => {
    setScrollProgress(scroll / window.innerHeight);
  }, 16), // ~60fps
  []
);
```

---

## Responsive Considerations

1. **Mobile (< 640px):**
   - Text sizes scale down appropriately (already in Tailwind)
   - Touch scroll is primary input
   - Scroll indicator visible and helpful

2. **Tablet (640px - 1024px):**
   - Balanced text sizing
   - Both touch and mouse wheel work
   - Padding adjusted

3. **Desktop (> 1024px):**
   - Full text sizes
   - Mouse wheel is primary input
   - Smooth momentum scrolling

---

## Testing Checklist for Implementation

- [ ] Page 1 (Hero) loads fully visible
- [ ] Page 2 (Philosophy) below viewport at load
- [ ] Wheel scroll down → Page 1 fades, Page 2 fades in
- [ ] Scroll progress is proportional (not snapping)
- [ ] 100% scroll down → Page 2 fully visible, Page 1 invisible
- [ ] Continue scrolling → Pipeline section appears
- [ ] Scroll back up → Animation reverses
- [ ] Touch/trackpad scroll works on mobile
- [ ] Text remains readable during fade
- [ ] Scroll indicator visible on Page 1
- [ ] Scroll indicator hides after scrolling starts
- [ ] No layout shift or flickering
- [ ] 60fps smooth animation
- [ ] Responsive on mobile/tablet/desktop
- [ ] All existing animations still work (Pipeline, etc.)

---

## Summary of Changes

| Section | Change | Reason |
|---------|--------|--------|
| Hero (1) | Position absolute, full height, Framer Motion | Enable scroll animation |
| Philosophy (2) | Position absolute, full height, Framer Motion | Enable scroll animation |
| Pipeline (3) | Conditional render based on scrollProgress | Hide during scroll phase |
| Architecture (4) | Conditional render based on scrollProgress | Hide during scroll phase |
| Footer (5) | Conditional render based on scrollProgress | Hide during scroll phase |
| New | Scroll container logic | Manage scroll state |
| New | useScrollProgress hook | Reusable scroll detection |
| New | ScrollIndicator component | Visual scroll affordance |

---

## No Changes Needed

- ✓ App.css (existing styles remain compatible)
- ✓ InputHubNode component
- ✓ StateDetectionNode component
- ✓ LatentSpaceNode component
- ✓ PoseRotatorNode component
- ✓ IPhoneNode component
- ✓ OfflineArchitectureGrid import and usage
- ✓ Footer structure
- ✓ All color variables and theming
- ✓ Lucide icons usage
- ✓ Tailwind configuration

---
