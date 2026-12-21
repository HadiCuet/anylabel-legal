#!/usr/bin/env python3
"""Builds the pages from the Markdown sources: support.md -> index.html, privacy-policy.md -> privacy.html,
terms-of-use.md -> terms.html. Each source line is a heading, a list item, a rule (---), a footer (starting with ©)
or a paragraph; inline it knows **bold**, `code` and [links](url)."""
import html
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = [("support.md", "index.html", "Support"), ("privacy-policy.md", "privacy.html", "Privacy"),
         ("terms-of-use.md", "terms.html", "Terms")]

STYLE = """
  :root { --fg:#1b1418; --muted:#6a5f66; --bg:#fbf8f9; --panel:#f3edf0; --border:#e8dfe3; --accent:#d1006f; }
  @media (prefers-color-scheme: dark) {
    :root { --fg:#f5eff2; --muted:#b3a6ad; --bg:#121012; --panel:#1f1a1d; --border:#33292e; --accent:#ff5cab; }
  }
  * { box-sizing:border-box; }
  html, body { margin:0; padding:0; background:var(--bg); color:var(--fg);
    font:16px/1.65 -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, system-ui, sans-serif;
    -webkit-font-smoothing:antialiased; }
  main { max-width:760px; margin:0 auto; padding:28px 24px 80px; }
  nav { display:flex; gap:20px; align-items:baseline; flex-wrap:wrap; padding-bottom:18px; margin-bottom:36px;
    border-bottom:1px solid var(--border); font-size:0.95rem; }
  nav .app { font-weight:700; color:var(--fg); border:0; margin-right:auto; }
  nav a { color:var(--muted); border:0; }
  nav a[aria-current] { color:var(--accent); font-weight:600; }
  h1 { font-size:2.1rem; line-height:1.2; letter-spacing:-0.02em; margin:0 0 8px; }
  h2 { font-size:1.25rem; margin:40px 0 10px; letter-spacing:-0.01em; }
  h3 { font-size:1rem; margin:24px 0 8px; color:var(--muted); font-weight:600; text-transform:uppercase; letter-spacing:0.04em; }
  .effective { color:var(--muted); font-size:0.95rem; margin:0 0 16px; }
  hr { border:0; border-top:1px solid var(--border); margin:36px 0; }
  p, ul { margin:10px 0; }
  ul { padding-left:22px; }
  li { margin:6px 0; }
  a { color:var(--accent); text-decoration:none; border-bottom:1px solid color-mix(in srgb, var(--accent) 35%, transparent); }
  a:hover { border-bottom-color:var(--accent); }
  strong { font-weight:650; }
  code { font-family:ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size:0.9em; background:var(--panel);
    border:1px solid var(--border); padding:1px 6px; border-radius:4px; }
  footer { margin-top:48px; padding-top:24px; border-top:1px solid var(--border); color:var(--muted); font-size:0.9rem; }
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)


def body(lines):
    out, in_list = [], False
    for line in lines:
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("### "):
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.strip() == "---":
            out.append("<hr>")
        elif line.startswith("©"):
            out.append(f"<footer>{inline(line)}</footer>")
        elif line.startswith("**Effective date:**"):
            out.append(f'<p class="effective">{inline(line)}</p>')
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def nav(current):
    links = "".join(
        f'<a href="{page}"' + (' aria-current="page"' if page == current else "") + f">{name}</a>"
        for _, page, name in PAGES
    )
    return f'<nav><a class="app" href="index.html">AnyLabel</a>{links}</nav>'


def build(source, page):
    lines = (HERE / source).read_text(encoding="utf-8").splitlines()
    title = next(line[2:] for line in lines if line.startswith("# "))
    (HERE / page).write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>{STYLE}</style>
</head>
<body>
<main>
{nav(page)}
{body(lines)}
</main>
</body>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    for source, page, _ in PAGES:
        build(source, page)
