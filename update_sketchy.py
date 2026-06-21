import os

with open('arrow.txt', 'r', encoding='utf-8') as f:
    svg_content = f.read()

# Make the SVG React-compatible
svg_content = svg_content.replace('xmlns:xlink', 'xmlnsXlink')
svg_content = svg_content.replace('xlink:href', 'xlinkHref')
svg_content = svg_content.replace('preserveAspectRatio', 'preserveAspectRatio')
svg_content = svg_content.replace('patternContentUnits', 'patternContentUnits')
# viewBox is already camelCase in the snippet

# Insert className support
svg_content = svg_content.replace('<svg ', '<svg className={className} ')

react_component = f"""import React from 'react';

export default function SketchyArrow({{ className }}: {{ className?: string }}) {{
  return (
    {svg_content}
  );
}}
"""

with open('src/SketchyArrow.tsx', 'w', encoding='utf-8') as f:
    f.write(react_component)

print("SketchyArrow.tsx updated!")