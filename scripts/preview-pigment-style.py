from pathlib import Path
from urllib.parse import quote
import re
import sys

p = Path("scripts/preview-work-style.py")
text = p.read_text(encoding="utf-8")

pigment = """
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 1200 400"
     preserveAspectRatio="none">

  <defs>
    <radialGradient id="deposit">
      <stop offset="0%" stop-color="white"/>
      <stop offset="30%" stop-color="white"
            stop-opacity=".95"/>
      <stop offset="55%" stop-color="white"
            stop-opacity=".62"/>
      <stop offset="80%" stop-color="white"
            stop-opacity=".18"/>
      <stop offset="100%" stop-color="white"
            stop-opacity="0"/>
    </radialGradient>

    <filter id="pigment"
            x="-20%" y="-30%"
            width="140%" height="160%"
            color-interpolation-filters="sRGB">

      <feTurbulence
        type="fractalNoise"
        baseFrequency=".012 .038"
        numOctaves="4"
        seed="12"
        result="organic"/>

      <feDisplacementMap
        in="SourceGraphic"
        in2="organic"
        scale="32"
        xChannelSelector="R"
        yChannelSelector="G"
        result="distorted"/>

      <feGaussianBlur
        in="distorted"
        stdDeviation="4"
        result="softened"/>

      <feTurbulence
        type="fractalNoise"
        baseFrequency=".74"
        numOctaves="3"
        seed="8"
        result="grain"/>

      <feColorMatrix
        in="grain"
        type="matrix"
        values="
          0 0 0 0 0
          0 0 0 0 0
          0 0 0 0 0
          1 0 0 0 0"
        result="grainAlpha"/>

      <feComponentTransfer in="grainAlpha"
                           result="particles">
        <feFuncA
          type="table"
          tableValues="0.05 0.16 0.55 0.98 1"/>
      </feComponentTransfer>

      <feComposite
        in="softened"
        in2="particles"
        operator="in"/>

    </filter>
  </defs>

  <g filter="url(#pigment)">
    <ellipse cx="475" cy="200"
             rx="690" ry="230"
             fill="url(#deposit)"/>

    <ellipse cx="650" cy="145"
             rx="455" ry="150"
             fill="url(#deposit)"
             opacity=".48"/>

    <ellipse cx="590" cy="265"
             rx="440" ry="140"
             fill="url(#deposit)"
             opacity=".35"/>
  </g>
</svg>
"""

pigment_url = (
    "data:image/svg+xml,"
    + quote(pigment, safe="")
)

aura = '''
  .showcase {
    position: relative;
    isolation: isolate;

    --pigment-flip: 1;
    --pigment-opacity: 0.52;

    --pigment-main:
      var(--marker-color, #C9D5DB);

    --pigment-base:
      var(
        --cover-background,
        color-mix(
          in srgb,
          var(--pigment-main) 65%,
          #FAF9F6
        )
      );

    --pigment-accent:
      color-mix(
        in srgb,
        var(--pigment-main) 55%,
        #A5B2BE
      );
  }

  .showcase:has(
    a[href*="same-life-different-city"]
  ) {
    --pigment-accent: #A5B2BE;
  }

  .showcase:has(
    a[href*="homemix"]
  ) {
    --pigment-accent: #B9BEA4;
  }

  .showcase:nth-child(even of .showcase) {
    --pigment-flip: -1;
  }

  .showcase::before {
    content: "";
    position: absolute;
    inset: -12px 0;
    z-index: -1;
    pointer-events: none;

    background:
      radial-gradient(
        ellipse 40% 45% at 60% 28%,
        color-mix(
          in srgb,
          var(--pigment-accent) 65%,
          transparent
        ),
        transparent 100%
      ),

      radial-gradient(
        ellipse 45% 50% at 48% 77%,
        color-mix(
          in srgb,
          var(--pigment-accent) 35%,
          transparent
        ),
        transparent 100%
      ),

      linear-gradient(
        90deg,
        var(--pigment-base) 0%,
        var(--pigment-base) 25%,
        var(--pigment-main) 48%,
        color-mix(
          in srgb,
          var(--pigment-main) 75%,
          var(--pigment-accent)
        ) 65%,
        var(--pigment-base) 100%
      );

    mask-image:
      url("PIGMENT_URL"),
      linear-gradient(
        to bottom,
        transparent 0%,
        black 7%,
        black 93%,
        transparent 100%
      );

    mask-size: 100% 100%;
    mask-repeat: no-repeat;
    mask-mode: alpha;
    mask-composite: intersect;

    opacity: var(--pigment-opacity);

    transform: scaleX(var(--pigment-flip));

    transition:
      opacity 650ms ease,
      transform 650ms ease;
  }

  @media (hover: hover) and (pointer: fine) {
    .showcase:has(.project-cover:hover)::before {
      opacity: 0.58;
      transform:
        scaleX(var(--pigment-flip))
        scale(1.025);
    }
  }

  @media (max-width: 700px) {
    .showcase,
    .showcase:nth-child(even of .showcase) {
      --pigment-flip: 1;
    }

    .showcase::before {
      inset: 0;
      opacity: 0.32;
    }
  }

  @media (prefers-reduced-motion: reduce) {
    .showcase::before {
      transition: none;
    }

    .showcase:has(.project-cover:hover)::before {
      transform: scaleX(var(--pigment-flip));
    }
  }
'''

aura = aura.replace(
    "PIGMENT_URL",
    pigment_url
)

updated, count = re.subn(
    r'^aura\s*=\s*""".*?^"""',
    lambda _: 'aura = """' + aura + '"""',
    text,
    flags=re.S | re.M
)

assert count == 1, \
    "Aura block not found. No changes made."

compiled = compile(updated, str(p), "exec")

if len(sys.argv) == 1:
    sys.argv.append("D")

exec(compiled, {
    "__name__": "__main__",
    "__file__": str(p)
})

print("Mixed Media Pigment applied.")
