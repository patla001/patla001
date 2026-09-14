#!/usr/bin/env python3
"""Generate assets/hero.svg: an animated terminal for the GitHub profile README.

Edit SCRIPT below, then run:  python3 generate_hero.py
The animation is SMIL inside the SVG, which GitHub plays inside <img> tags,
so there is no GIF to record and the text stays crisp at any size.
"""
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "assets" / "hero.svg"

WIDTH = 800
FONT_SIZE = 13
CHAR_W = 7.8          # forced per-character advance on typed lines (keeps the cursor aligned)
LINE_H = 18
GAP_H = 12            # extra space for a Gap()
PAD_X = 20
TOP = 62
TYPE_S = 0.05         # seconds per typed character
HOLD_S = 6            # how long the finished screen stays up before resetting
PAUSE_S = 1           # blank pause between loops

COLORS = {
    "bg": "#0d1117", "bar": "#161b22", "border": "#30363d", "title": "#7d8590",
    "text": "#e6edf3", "muted": "#7d8590", "prompt": "#7ee787", "accent": "#ff694b",
    "ok": "#3fb950", "string": "#a5d6ff", "key": "#d2a8ff",
}


@dataclass
class Line:
    wait: float                                   # seconds after the previous step finishes
    segs: list = field(default_factory=list)      # [(color, text), ...]
    x: int = 0                                    # indent in characters


@dataclass
class Type:
    wait: float
    typed: list                                   # typed char by char after the "$ " prompt


@dataclass
class Gap:
    pass


@dataclass
class Cursor:
    wait: float


def model(n, total, name, value):
    label = f"ezer.{name} "
    return Line(0.28, [
        ("muted", f"{n} of {total} "), ("ok", "OK "), ("text", "created model "),
        ("accent", label), ("muted", "." * (16 - len(label)) + " "), ("string", value),
    ])


MODELS = [
    ("role", '"Data & AI Engineer"'),
    ("school", '"San Diego State University"'),
    ("location", '"San Diego, CA"'),
    ("stack", '["Python", "TypeScript", "SQL", "Databricks", "Snowflake"]'),
    ("focus", '"agentic RAG · MCP servers · data pipelines"'),
]

SCRIPT = [
    Type(0.4, [("accent", "dbt"), ("text", " run --select +ezer --target prod")]),
    Line(0.5, [("muted", "15:37:55  Running with dbt=1.9.0")]),
    Line(0.25, [("muted", f"15:37:56  Found {len(MODELS)} models, 48 sources, 0 errors")]),
    Line(0.25, [("muted", "15:37:56  Concurrency: 8 threads (target='prod')")]),
    Gap(),
    *[model(i + 1, len(MODELS), name, value) for i, (name, value) in enumerate(MODELS)],
    Gap(),
    Line(0.5, [("ok", "Completed successfully")]),
    Line(0.2, [("text", "Done. "), ("ok", f"PASS={len(MODELS)}"), ("text", " WARN=0 ERROR=0 SKIP=0 "),
               ("key", f"TOTAL={len(MODELS)}")]),
    Gap(),
    Type(0.7, [("prompt", "echo"), ("text", " $CURRENTLY")]),
    Line(0.3, [("string", "shipping agentic RAG apps + MCP tools on Databricks & AWS Bedrock")]),
    Gap(),
    Cursor(0.4),
]


def tspans(segs):
    return "".join(f'<tspan fill="{COLORS[c]}">{escape(t, quote=False)}</tspan>' for c, t in segs)


def show_at(t, dur=0.15):
    return (f'<animate attributeName="opacity" from="0" to="1" begin="loop.begin+{t:.2f}s" '
            f'dur="{dur}s" fill="freeze"/>'
            '<animate attributeName="opacity" from="1" to="0" begin="loop.end" dur="0.001s" fill="freeze"/>')


def build():
    body, t, y = [], 0.0, TOP
    for step in SCRIPT:
        if isinstance(step, Gap):
            y += GAP_H
            continue
        t += step.wait

        if isinstance(step, Line):
            x = PAD_X + step.x * CHAR_W
            body.append(f'<g opacity="0"><text x="{x}" y="{y}" xml:space="preserve">'
                        f'{tspans(step.segs)}</text>{show_at(t)}</g>')

        elif isinstance(step, Type):
            chars = [(c, ch) for c, text in step.typed for ch in text]
            n = len(chars)
            parts = [f'<tspan fill="{COLORS["muted"]}">$ </tspan>']
            for i, (c, ch) in enumerate(chars):
                parts.append(f'<tspan fill="{COLORS[c]}" opacity="0">{escape(ch, quote=False)}'
                             f'{show_at(t + i * TYPE_S, 0.001)}</tspan>')
            length = (n + 2) * CHAR_W
            body.append(f'<g opacity="0"><text x="{PAD_X}" y="{y}" xml:space="preserve" '
                        f'textLength="{length}" lengthAdjust="spacing">{"".join(parts)}</text>'
                        f'{show_at(t, 0.001)}</g>')
            # Block cursor that follows the typing, then disappears once output starts.
            xs = ";".join(f"{PAD_X + (2 + i) * CHAR_W:.1f}" for i in range(n + 1))
            keys = ";".join(f"{i / (n + 1):.4f}" for i in range(n + 1))
            end = t + n * TYPE_S
            body.append(
                f'<rect x="{PAD_X + 2 * CHAR_W}" y="{y - FONT_SIZE + 2}" width="{CHAR_W}" height="{FONT_SIZE + 2}" '
                f'fill="{COLORS["text"]}" opacity="0">'
                f'<animate attributeName="x" calcMode="discrete" values="{xs}" keyTimes="{keys}" '
                f'begin="loop.begin+{t:.2f}s" dur="{(n + 1) * TYPE_S:.2f}s" fill="freeze"/>'
                f'<animate attributeName="opacity" from="0" to="1" begin="loop.begin+{t:.2f}s" dur="0.001s" fill="freeze"/>'
                f'<animate attributeName="opacity" from="1" to="0" begin="loop.begin+{end + 0.3:.2f}s" dur="0.001s" fill="freeze"/>'
                f'</rect>')
            t = end

        elif isinstance(step, Cursor):
            body.append(
                f'<g opacity="0"><text x="{PAD_X}" y="{y}" xml:space="preserve">'
                f'<tspan fill="{COLORS["muted"]}">$ </tspan></text>'
                f'<rect x="{PAD_X + 2 * CHAR_W}" y="{y - FONT_SIZE + 2}" width="{CHAR_W}" height="{FONT_SIZE + 2}" '
                f'fill="{COLORS["text"]}"><animate attributeName="opacity" values="1;1;0;0" '
                f'keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></rect>{show_at(t)}</g>')

        y += LINE_H

    height = y + 14
    loop_s = t + HOLD_S
    title = "patla001@sdsu: ~/profile — dbt run"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img" font-family="ui-monospace, SFMono-Regular, 'Cascadia Code', Menlo, Consolas, 'DejaVu Sans Mono', monospace">
  <title>Ezer Patlan: Data &amp; AI Engineer at San Diego State University</title>
  <!-- Generated by generate_hero.py. Edit SCRIPT there instead of this file. -->
  <rect width="0" height="0" display="none">
    <animate id="loop" attributeName="x" from="0" to="0" begin="0s; loop.end+{PAUSE_S}s" dur="{loop_s:.2f}s"/>
  </rect>
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="8" fill="{COLORS["bg"]}" stroke="{COLORS["border"]}"/>
  <path d="M0.5 30 V8.5 a8 8 0 0 1 8 -8 H{WIDTH - 8.5} a8 8 0 0 1 8 8 V30 Z" fill="{COLORS["bar"]}"/>
  <line x1="0.5" y1="30.5" x2="{WIDTH - 0.5}" y2="30.5" stroke="{COLORS["border"]}"/>
  <circle cx="18" cy="15.5" r="5.5" fill="#ff5f57"/><circle cx="36" cy="15.5" r="5.5" fill="#febc2e"/><circle cx="54" cy="15.5" r="5.5" fill="#28c840"/>
  <text x="{WIDTH / 2}" y="20" text-anchor="middle" font-size="11" fill="{COLORS["title"]}">{escape(title, quote=False)}</text>
  <g font-size="{FONT_SIZE}">
    {chr(10).join("    " + b for b in body).lstrip()}
  </g>
</svg>
'''


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.1f} KB)")
