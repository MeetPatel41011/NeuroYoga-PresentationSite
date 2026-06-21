# How to Use This Prompt with Gemini CLI

## Quick Reference

You have three files that work together:

1. **GEMINI_PROMPT.md** - Long-form specification with all context
2. **GEMINI_CLI_COMMAND.txt** - Direct copy-paste prompt 
3. **IMPLEMENTATION_SPEC.md** - Technical deep-dive reference

---

## Method 1: Direct CLI Command (Recommended)

### With API Key

```bash
export GEMINI_API_KEY="your-api-key-here"

gemini -m gemini-2.0-flash \
  --input "Transform the provided React App.tsx to implement a full-page scroll experience between the Hero and Philosophy sections. Here's the specification: [PASTE CONTENTS OF IMPLEMENTATION_SPEC.md]"
```

### With Config File

```bash
gemini --config=gemini-config.json \
  "Transform the provided React App.tsx according to the specification in IMPLEMENTATION_SPEC.md"
```

---

## Method 2: Using Input File

### Create a combined input file:

```bash
cat > INPUT.txt << 'EOF'
# NeuroYoga Scroll Transformation

I have a React app (App.tsx) with a NeuroYoga pipeline visualization. I need to:

1. Convert the first two sections (Hero and Philosophy) into a full-page scroll experience
2. When scrolled, smoothly transition from Page 1 (Hero) to Page 2 (Philosophy)
3. After reaching Page 2 fully, show the Pipeline visualization normally

## Page 1 Requirements:
- Heading: "NeuroYoga. An on-device AI pipeline that predicts the perfect yoga schedule based exactly on what your body needs—powered by smartwatch biometrics."
- Background: linear-gradient(135deg, rgba(245, 167, 107, 0.95) 0%, rgba(220, 113, 76, 0.95) 100%)
- Styling: Large serif italic text, white
- Clip-path bottom: polygon(0 0, 100% 0, 100% 85%, 0 100%)
- Add animated scroll indicator at bottom
- Z-index: 2

## Page 2 Requirements:
- Heading: "100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture."
- Background: linear-gradient(135deg, rgba(210, 140, 90, 0.95) 0%, rgba(180, 100, 60, 0.95) 100%)
- Styling: Same as Page 1
- Clip-path top: polygon(0 15%, 100% 0, 100% 100%, 0 100%)
- Z-index: 1

## Scroll Mechanics:
- Detect wheel and touch scroll
- Smoothly animate Page 1 fade-out and up
- Smoothly animate Page 2 fade-in and up
- After Page 2 fully visible, show Pipeline, Architecture, and Footer sections
- Use Framer Motion for animations
- Maintain all existing functionality

## Code Constraints:
- Use React hooks (useState, useEffect, useRef)
- Use Framer Motion motion.div for animations
- Keep Tailwind CSS classes
- Maintain TypeScript types
- Support mobile touch and desktop wheel scrolling
- Smooth 60fps animations
- No external scroll libraries

[PASTE CONTENTS OF IMPLEMENTATION_SPEC.md HERE]

Provide the updated App.tsx file with all scroll logic, animations, and preserved functionality. Also note any new CSS needed.
EOF

gemini --input INPUT.txt
```

---

## Method 3: Interactive Prompt in Terminal

```bash
# Open interactive gemini shell
gemini shell

# Then type:
cat << 'EOF'

Transform my React app (App.tsx) to include a full-page scroll experience. 

Current: 5 sections displayed sequentially
New: First 2 sections become scroll-driven pages, remaining 3 sections appear after scroll completes

Page 1 (Hero - NeuroYoga description):
- Fade out and translate up as user scrolls
- Warm orange gradient background
- Large serif italic text

Page 2 (Philosophy - On-device AI quote):
- Fade in and translate up as user scrolls
- Warm brown gradient background  
- Same text styling as Page 1

Technical:
- Use Framer Motion for smooth animations
- Detect scroll with wheel and touch events
- Proportional animation to scroll distance (not snap-based)
- Keep all existing components and functionality working
- Maintain dark theme and styling

[PASTE IMPLEMENTATION_SPEC.md contents if needed for more detail]

EOF
```

---

## Method 4: Piping a File

```bash
# Pipe the spec directly to gemini
cat IMPLEMENTATION_SPEC.md | gemini "Transform App.tsx according to this specification"

# Or with your prompt file
cat GEMINI_CLI_COMMAND.txt | gemini
```

---

## Method 5: Using Google AI Studio (Web UI Alternative)

If you prefer the web interface:

1. Go to https://aistudio.google.com
2. Create a new chat
3. Paste the contents of `GEMINI_CLI_COMMAND.txt`
4. Attach your `App.tsx` file if possible
5. Click "Send"

---

## Step-by-Step Guide

### Step 1: Prepare Your Files

```bash
# Make sure you have:
ls -la
# - App.tsx (from /mnt/user-data/uploads/)
# - App.css (from /mnt/user-data/uploads/)
# - IMPLEMENTATION_SPEC.md (generated)
# - GEMINI_CLI_COMMAND.txt (generated)
```

### Step 2: Choose Your Input Method

**Option A - Simple (copy-paste prompt):**
```bash
# Just copy GEMINI_CLI_COMMAND.txt and paste into gemini CLI
cat GEMINI_CLI_COMMAND.txt
```

**Option B - With Files (recommended):**
```bash
# Include context files if gemini supports it
gemini "Here is my current App.tsx: [content of App.tsx]

Here is my current App.css: [content of App.css]

Here are the requirements: [content of IMPLEMENTATION_SPEC.md]

Please provide the updated App.tsx"
```

### Step 3: Send the Prompt

```bash
# Using one of the methods above
gemini --model gemini-2.0-flash [your-input-method]
```

### Step 4: Parse the Response

Gemini will provide:
1. Updated App.tsx code
2. Explanation of changes
3. CSS notes if needed

Save as:
```bash
# Save the App.tsx response
echo "[gemini response - App.tsx part]" > App-updated.tsx

# Verify it looks good
diff App.tsx App-updated.tsx | head -50
```

### Step 5: Integrate into Your Project

```bash
# Backup original
cp App.tsx App.tsx.backup

# Replace with updated version
cp App-updated.tsx App.tsx

# Test with your build process
npm run dev
# or
yarn dev
```

---

## Full Example (Copy & Paste Ready)

Save this as `run-transformation.sh`:

```bash
#!/bin/bash

set -e

echo "🚀 Starting NeuroYoga Scroll Transformation"
echo "==========================================="
echo ""

# Check files exist
if [ ! -f "App.tsx" ]; then
  echo "❌ Error: App.tsx not found"
  exit 1
fi

echo "📄 Files found:"
echo "  - App.tsx ✓"
echo "  - App.css ✓"
echo ""

echo "📋 Prompt prepared. Sending to Gemini..."
echo ""

# Create combined prompt
cat > GEMINI_TRANSFORM_INPUT.txt << 'PROMPT_EOF'
I need to transform a React app that displays multiple sections sequentially into one with a full-page scroll experience.

## Current App Structure:
- Section 1: Hero with "NeuroYoga" title and description
- Section 2: Philosophy quote about on-device AI
- Section 3: Interactive pipeline visualization
- Section 4: Architecture grid
- Section 5: Footer

## Desired Change:
Sections 1 & 2 become scroll-driven pages with smooth transitions, then Sections 3-5 appear normally.

## Page 1 Spec:
Heading: "NeuroYoga. An on-device AI pipeline that predicts the perfect yoga schedule based exactly on what your body needs—powered by smartwatch biometrics."
Background: linear-gradient(135deg, rgba(245, 167, 107, 0.95) 0%, rgba(220, 113, 76, 0.95) 100%)
Styling: Serif italic, large text
Clip-path: polygon(0 0, 100% 0, 100% 85%, 0 100%)

## Page 2 Spec:
Heading: "100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture."
Background: linear-gradient(135deg, rgba(210, 140, 90, 0.95) 0%, rgba(180, 100, 60, 0.95) 100%)
Styling: Same as Page 1
Clip-path: polygon(0 15%, 100% 0, 100% 100%, 0 100%)

## Implementation:
- Detect wheel and touch scroll
- Animate Page 1: fade out and translate up
- Animate Page 2: fade in and translate up from below
- After Page 2, show Pipeline, Architecture, Footer
- Use Framer Motion, React hooks, Tailwind CSS
- Maintain all existing functionality
- Keep dark theme

Please provide the complete updated App.tsx file.
PROMPT_EOF

# Send to Gemini
echo "📤 Sending prompt to Gemini API..."
gemini --model gemini-2.0-flash < GEMINI_TRANSFORM_INPUT.txt > GEMINI_RESPONSE.txt 2>&1

echo "✅ Response received!"
echo ""
echo "📝 Response saved to: GEMINI_RESPONSE.txt"
echo ""
echo "Next steps:"
echo "1. Review GEMINI_RESPONSE.txt"
echo "2. Extract the App.tsx code section"
echo "3. Replace your current App.tsx"
echo "4. Run 'npm run dev' to test"
echo ""

# Show first 100 lines of response
echo "Preview of response (first 50 lines):"
echo "====================================="
head -50 GEMINI_RESPONSE.txt

```

Run it:
```bash
chmod +x run-transformation.sh
./run-transformation.sh
```

---

## Troubleshooting

### Error: "Gemini CLI not installed"
```bash
# Install Gemini CLI
npm install -g @google-ai/cli
# or
pip install google-generativeai

# Or use the web interface at aistudio.google.com
```

### Error: "API key not found"
```bash
# Set your API key
export GEMINI_API_KEY="your-actual-key"

# Verify it's set
echo $GEMINI_API_KEY
```

### Response is incomplete
```bash
# Gemini may have truncated due to length
# Try sending in smaller chunks:

# 1. First ask for the scroll logic only
# 2. Then ask for the component updates separately
# 3. Combine the responses
```

### Generated code has errors
```bash
# Ask Gemini to fix specific issues:
# "Fix this error in the generated App.tsx: [error message]"

# Or provide feedback:
# "The scroll animation is too slow. Make it snappier."
```

---

## Expected Output

Gemini will provide (in this order):

1. **Explanation** - How the scroll mechanism works
2. **Updated App.tsx** - Complete file with all changes
3. **CSS notes** - Any custom CSS or Tailwind tips
4. **Testing tips** - How to verify it works
5. **Optional enhancements** - Suggestions for improvements

---

## Next: After Getting the Response

```bash
# 1. Copy the new App.tsx section from response
cp GEMINI_RESPONSE.txt response-backup.txt
# Extract manually or use sed/awk to grab the code section

# 2. Test locally
npm run dev

# 3. Check scroll behavior
# - Scroll on Page 1 (Hero)
# - Scroll should show Page 2 (Philosophy)
# - Continue scrolling should show Pipeline

# 4. Verify everything still works
# - Touch scroll on mobile/tablet
# - Wheel scroll on desktop
# - All existing animations work
# - No layout shift or jank

# 5. If issues, ask Gemini for adjustments
# "The scroll animation is choppy. How can I optimize it?"
```

---

## Final Notes

- Keep your original App.tsx backed up (App.tsx.backup)
- Test thoroughly before deploying
- The scroll experience should feel premium and smooth
- If Gemini's response needs tweaking, iterate: ask follow-up questions with specific feedback
- Consider version control (git) to track changes

---

## Quick Command Reference

```bash
# List what you have
ls -1 *.{md,txt,tsx,css} 2>/dev/null

# Run transformation
gemini < GEMINI_CLI_COMMAND.txt > output.md

# Check output
wc -l output.md  # See how much was generated

# Extract code
grep -A 500 "```tsx" output.md | head -200  # First 200 lines of code

# Test
npm run dev
```

---

Good luck! 🎉
