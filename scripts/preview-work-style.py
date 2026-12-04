from pathlib import Path
import re
import sys
import shutil
import tempfile

mode = sys.argv[1].upper()
assert mode in ("B", "D", "OFF")

p = Path("src/components/ProjectShowcase.astro")
original = p.read_text(encoding="utf-8")

text = re.sub(
    r"/\* WORK-STYLE-START \*/.*?/\* WORK-STYLE-END \*/",
    "",
    original,
    flags=re.S
)

assert text.count("</style>") == 1

aura = """
  .showcase {
    position: relative;
    isolation: isolate;

    --aura-x: 40%;
    --aura-direction: 90deg;
    --aura-strength: 0.30;

    --aura-color: var(--marker-color, #C9D5DB);

    --aura-base: var(
      --cover-background,
      color-mix(
        in srgb,
        var(--aura-color) 65%,
        #FAF9F6
      )
    );
  }

  .showcase:nth-child(even of .showcase) {
    --aura-x: 60%;
    --aura-direction: 270deg;
  }

  .showcase::before {
    content: "";
    position: absolute;
    inset: -28px 0;
    z-index: -1;
    pointer-events: none;

    background: linear-gradient(
      var(--aura-direction),
      var(--aura-base) 0%,
      var(--aura-base) 30%,
      var(--aura-color) 52%,
      var(--aura-color) 72%,
      var(--aura-base) 100%
    );

    mask-image:
      radial-gradient(
        ellipse 70% 95%
        at var(--aura-x) 50%,
        black 0%,
        rgba(0,0,0,0.90) 25%,
        rgba(0,0,0,0.65) 45%,
        rgba(0,0,0,0.32) 65%,
        rgba(0,0,0,0.09) 85%,
        transparent 100%
      ),
      linear-gradient(
        to bottom,
        transparent 0%,
        rgba(0,0,0,0.65) 10%,
        black 23%,
        black 77%,
        rgba(0,0,0,0.65) 90%,
        transparent 100%
      ),
      url("data:image/svg+xml,%0A%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%0A%20%20%20%20%20width%3D%22180%22%20height%3D%22180%22%3E%0A%20%20%3Cfilter%20id%3D%22grain%22%3E%0A%20%20%20%20%3CfeTurbulence%0A%20%20%20%20%20%20type%3D%22fractalNoise%22%0A%20%20%20%20%20%20baseFrequency%3D%220.95%22%0A%20%20%20%20%20%20numOctaves%3D%223%22%0A%20%20%20%20%20%20stitchTiles%3D%22stitch%22%2F%3E%0A%20%20%20%20%3CfeColorMatrix%20type%3D%22matrix%22%20values%3D%22%0A%20%20%20%20%20%200%200%200%200%200%0A%20%20%20%20%20%200%200%200%200%200%0A%20%20%20%20%20%200%200%200%200%200%0A%20%20%20%20%20%201%200%200%200%200%22%2F%3E%0A%20%20%20%20%3CfeComponentTransfer%3E%0A%20%20%20%20%20%20%3CfeFuncA%20type%3D%22linear%22%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20slope%3D%221.8%22%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20intercept%3D%22-0.4%22%2F%3E%0A%20%20%20%20%3C%2FfeComponentTransfer%3E%0A%20%20%20%20%3CfeComponentTransfer%3E%0A%20%20%20%20%20%20%3CfeFuncA%20type%3D%22linear%22%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20slope%3D%220.6%22%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20intercept%3D%220.4%22%2F%3E%0A%20%20%20%20%3C%2FfeComponentTransfer%3E%0A%20%20%3C%2Ffilter%3E%0A%20%20%3Crect%20width%3D%22100%25%22%20height%3D%22100%25%22%0A%20%20%20%20%20%20%20%20filter%3D%22url%28%23grain%29%22%2F%3E%0A%3C%2Fsvg%3E%0A");

    mask-size:
      100% 100%,
      100% 100%,
      180px 180px;

    mask-repeat:
      no-repeat,
      no-repeat,
      repeat;

    mask-mode: alpha;
    mask-composite: intersect;

    opacity: var(--aura-strength);

    transition:
      transform 650ms ease,
      opacity 650ms ease;
  }

  @media (hover: hover) and (pointer: fine) {
    .showcase:has(.project-cover:hover)::before {
      transform: scale(1.035);
      opacity: 0.34;
    }
  }

  @media (max-width: 700px) {
    .showcase,
    .showcase:nth-child(even of .showcase) {
      --aura-x: 50%;
      --aura-direction: 180deg;
    }

    .showcase::before {
      inset: -16px 0;
      opacity: 0.25;
    }
  }

  @media (prefers-reduced-motion: reduce) {
    .showcase::before {
      transition: none;
    }

    .showcase:has(.project-cover:hover)::before {
      transform: none;
    }
  }
"""

editorial = """
  :global(body) {
    counter-reset: portfolio-work;
  }

  .showcase {
    counter-increment: portfolio-work;
  }

  .project-copy::before {
    content: counter(portfolio-work, decimal-leading-zero) " /";
    display: block;
    margin-bottom: 16px;
    font-size: 11px;
    font-weight: 300;
    letter-spacing: 0.14em;
    color: #857E77;
  }

  .showcase + .showcase::after {
    content: "";
    position: absolute;
    top: -28px;
    left: 0;
    right: 0;
    height: 1px;
    background: #D6D0C8;
    opacity: 0.8;
    pointer-events: none;
  }
"""

css = ""

if mode in ("B", "D"):
    css = aura

if mode == "D":
    css += editorial

if css:
    block = (
        "\n/* WORK-STYLE-START */\n"
        + css
        + "\n/* WORK-STYLE-END */\n"
    )
    text = text.replace("</style>", block + "</style>")

backup = Path(tempfile.mkdtemp(prefix="portfolio-work-style-"))
shutil.copy2(p, backup / p.name)

p.write_text(text, encoding="utf-8")

print("Portfolio work style:", mode)
print("Backup:", backup)
