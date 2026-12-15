"""Draws assets/temporal-ai-agents-dark.svg and -light.svg for the profile README.

Run: python3 tools/draw_architecture.py   (from the github-profile folder)
Facts come from temporal-ai-agents: docs/kafka-topics.md and config defaults
(LEASE_DURATION 30s, RECONCILE_INTERVAL 15s).
"""
from pathlib import Path

THEMES = {
    "dark": dict(bg="#0d1117", box="#161b22", line="#30363d", text="#e6edf3", muted="#8b949e",
                 arrow="#6e7681", topic="#d29922", db="#58a6ff", bad="#f85149"),
    "light": dict(bg="#ffffff", box="#f6f8fa", line="#d0d7de", text="#1f2328", muted="#59636e",
                  arrow="#8c959f", topic="#9a6700", db="#0969da", bad="#cf222e"),
}

W, H = 980, 460


def box(x, y, w, h, title, sub="", kind="svc"):
    stroke = {"svc": "line", "topic": "topic", "db": "db", "bad": "bad"}[kind]
    dash = ' stroke-dasharray="5 4"' if kind in ("topic", "bad") else ""
    cy = y + h / 2
    t_y, s_y = (cy - 3, cy + 13) if sub else (cy + 5, None)
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{{box}}" stroke="{{{stroke}}}" stroke-width="1.5"{dash}/>',
           f'<text x="{x + w / 2}" y="{t_y}" class="t" text-anchor="middle">{title}</text>']
    if sub:
        out.append(f'<text x="{x + w / 2}" y="{s_y}" class="s" text-anchor="middle">{sub}</text>')
    return "\n".join(out)


def path(d, color="arrow", dashed=False, both=False):
    dash = ' stroke-dasharray="4 4"' if dashed else ""
    start = f' marker-start="url(#a-{color})"' if both else ""
    return f'<path d="{d}" fill="none" stroke="{{{color}}}" stroke-width="1.5"{dash} marker-end="url(#a-{color})"{start}/>'


def label(x, y, text, anchor="middle"):
    return f'<text x="{x}" y="{y}" class="l" text-anchor="{anchor}">{text}</text>'


BODY = "\n".join([
    # title
    '<text x="20" y="32" class="h" text-anchor="start">temporal-ai-agents</text>',
    '<text x="20" y="52" class="s" text-anchor="start">How a long-running agent run survives a crash</text>',
    # row A
    box(20, 90, 110, 48, "Client"),
    box(170, 90, 200, 48, "API server", "POST /runs"),
    box(410, 90, 170, 48, "agent.runs", "run_created · run_continue", "topic"),
    box(620, 90, 150, 48, "Dispatcher", "picks the next step"),
    # row B
    box(170, 204, 200, 60, "Postgres", "runs · steps · attempts · keys", "db"),
    box(410, 210, 170, 48, "Reconciler", "every 15 s: stale leases"),
    box(620, 210, 150, 48, "agent.steps", "job + idempotency key", "topic"),
    box(810, 210, 150, 48, "Step workers", "claim · execute · complete"),
    # row C
    box(410, 340, 170, 48, "Retry relayer", "waits out the backoff"),
    box(620, 340, 150, 48, "agent.steps.retry", "transient failures", "topic"),
    box(810, 340, 150, 48, "agent.steps.dlq", "terminal failures", "bad"),
    # arrows
    path("M130 114 H166"),
    path("M370 114 H406"),
    path("M580 114 H616"),
    path("M695 138 V206"),
    path("M770 234 H806"),
    path("M870 210 V66 H495 V86"), label(682, 60, "step done → run_continue"),
    path("M270 138 V200"), label(278, 175, "persist run", "start"),
    path("M850 258 V306 H700 V336", "topic"),
    path("M905 258 V336", "bad"),
    path("M620 364 H584", "topic"),
    path("M560 340 V284 H700 V262", "topic"), label(630, 279, "re-publish"),
    path("M410 234 H374"), label(392, 226, "scan"),
    path("M495 210 V142"), label(502, 180, "requeue", "start"),
    path("M825 258 V296 H300 V268", "db", dashed=True, both=True),
    label(430, 312, "each step is claimed with a 30 s lease"),
    # caption
    '<text x="20" y="428" class="c" text-anchor="start">If a worker dies mid-step, its lease runs out. The reconciler finds the stale step and puts it back on the queue,</text>',
    '<text x="20" y="446" class="c" text-anchor="start">and retries carry the same idempotency key. Transient failures back off and retry; terminal ones go to the dead-letter topic.</text>',
])


def render(theme):
    c = THEMES[theme]
    markers = "".join(
        f'<marker id="a-{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{c[k]}"/></marker>'
        for k in ("arrow", "topic", "db", "bad"))
    style = (f'text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}'
             f'.h{{font-size:17px;font-weight:600;fill:{c["text"]}}}'
             f'.t{{font-size:13px;font-weight:600;fill:{c["text"]}}}'
             f'.s{{font-size:11px;fill:{c["muted"]}}}'
             f'.l{{font-size:11px;fill:{c["muted"]};font-style:italic}}'
             f'.c{{font-size:12px;fill:{c["muted"]}}}')
    body = BODY.format(**c)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="temporal-ai-agents architecture: API, Kafka topics, dispatcher, step workers, Postgres leases, reconciler, retry relayer and dead-letter topic">'
            f'<defs>{markers}<style>{style}</style></defs>'
            f'<rect width="{W}" height="{H}" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>\n{body}\n</svg>\n')


out = Path(__file__).resolve().parent.parent / "assets"
out.mkdir(exist_ok=True)
for name in THEMES:
    (out / f"temporal-ai-agents-{name}.svg").write_text(render(name))
    print("wrote", out / f"temporal-ai-agents-{name}.svg")
