# Mock UX DRD for On-Device Inference UI

## What (Component Patterns)
- Real-time inference loading overlay.
- Display a skeleton or shimmer effect for 2-3 seconds.
- Transition smoothly to the final result card.

## How (Implementation Tokens)
- Colors: `bg-surface-elevated` for cards, `text-primary-muted` for loading text.
- Spacing: `p-6` for internal padding, `gap-4` for flex layouts.
- Typography: `text-sm font-medium` for subtext.

## Why (UX Rationale)
- We use a shimmer effect instead of a blocking spinner so the user maintains context that a personalized recommendation is actively being generated on their device, emphasizing privacy and localized processing.
