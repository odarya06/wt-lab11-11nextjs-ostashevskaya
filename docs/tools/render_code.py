#!/usr/bin/env python3
"""Рендер фрагментов исходного кода WT-11 в изображения редактора."""
import html
import sys
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import (
    CssLexer,
    JsonLexer,
    TsxLexer,
    TypeScriptLexer,
)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp_shot import Chrome

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "docs" / "screenshots"
TMP = BASE / "docs" / "tmp"
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)

STYLE = HtmlFormatter(style="monokai").get_style_defs(".highlight")

TEMPLATE = """<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:#1e1e1e; color:#d4d4d4;
         font-family: -apple-system, "SF Pro Text", "Segoe UI", sans-serif; }}
  .window {{ background:#1e1e1e; }}
  .titlebar {{ height:38px; background:#323233; display:flex; align-items:center;
               padding:0 14px; gap:8px; color:#cccccc; font-size:13px; }}
  .dot {{ width:12px; height:12px; border-radius:50%; }}
  .red {{ background:#ff5f57; }} .yellow {{ background:#febc2e; }}
  .green {{ background:#28c840; }}
  .title {{ margin-left:12px; opacity:.85; }}
  .tabbar {{ height:38px; background:#252526; display:flex; align-items:end;
             padding:0 12px; border-bottom:1px solid #1b1b1b; }}
  .tab {{ height:36px; background:#1e1e1e; color:#ffffff; display:flex;
          align-items:center; padding:0 16px; font-size:13px;
          border-top:1px solid #007acc; gap:8px; }}
  .tab .icon {{ color:#519aba; font-weight:700; }}
  .breadcrumb {{ padding:7px 18px; background:#1e1e1e; color:#8a8a8a;
                 font-size:12px; border-bottom:1px solid #2b2b2b; }}
  .highlight {{ background:#1e1e1e !important; }}
  pre {{ margin:0; padding:14px 0 22px 0; font-size:14px; line-height:1.5; }}
  .highlight pre {{ font-family: "SF Mono", Menlo, Consolas, monospace; }}
  table.highlighttable {{ border-spacing:0; }}
  td.linenos {{ color:#5a5a5a; padding-left:18px; padding-right:14px;
                text-align:right; vertical-align:top; user-select:none;
                border-right:1px solid #2b2b2b; }}
  td.code {{ padding-left:16px; vertical-align:top; }}
  {style}
</style></head>
<body><div class="window">
  <div class="titlebar"><span class="dot red"></span><span class="dot yellow"></span>
  <span class="dot green"></span><span class="title">{window_title}</span></div>
  <div class="tabbar"><div class="tab"><span class="icon">{icon}</span>{file_name}</div></div>
  <div class="breadcrumb">{breadcrumb}</div>
  {body}
</div></body></html>"""


def build(name, path, start, end, lexer, icon):
    path = BASE / path
    lines = path.read_text(encoding="utf-8").splitlines()
    code = "\n".join(lines[start - 1:end])
    formatter = HtmlFormatter(
        style="monokai",
        linenos="table",
        linenostart=start,
        cssclass="highlight",
    )
    body = highlight(code, lexer, formatter)
    html_text = TEMPLATE.format(
        style=STYLE,
        window_title="Visual Studio Code",
        file_name=html.escape(path.name),
        icon=html.escape(icon),
        breadcrumb=html.escape(str(path.relative_to(BASE))),
        body=body,
    )
    html_path = TMP / f"{name}.html"
    html_path.write_text(html_text, encoding="utf-8")
    return html_path, name


def main():
    jobs = [
        ("code-01-package", "package.json", 1, 24, JsonLexer(), "{}"),
        ("code-02-layout", "app/layout.tsx", 1, 39, TsxLexer(), "TSX"),
        ("code-03-home", "app/page.tsx", 1, 49, TsxLexer(), "TSX"),
        ("code-04-about", "app/about/page.tsx", 1, 29, TsxLexer(), "TSX"),
        ("code-05-products", "app/products/page.tsx", 1, 52, TsxLexer(), "TSX"),
        ("code-06-card", "app/components/ProductCard.tsx", 1, 42, TsxLexer(), "TSX"),
        ("code-07-api", "app/api/products/route.ts", 1, 5, TypeScriptLexer(), "TS"),
        ("code-08-detail", "app/products/[id]/page.tsx", 1, 69, TsxLexer(), "TSX"),
        ("code-09-contacts", "app/contacts/page.tsx", 1, 38, TsxLexer(), "TSX"),
        ("code-10-data", "lib/products.ts", 1, 35, TypeScriptLexer(), "TS"),
        ("code-11-css", "app/globals.css", 1, 70, CssLexer(), "CSS"),
        ("code-12-config", "next.config.ts", 1, 9, TypeScriptLexer(), "TS"),
    ]

    chrome = Chrome()
    try:
        for name, path, start, end, lexer, icon in jobs:
            html_path, _ = build(name, path, start, end, lexer, icon)
            chrome.open(html_path.as_uri())
            chrome.screenshot(str(OUT / f"{name}.png"), full=True)
            print(name)
    finally:
        chrome.close()


if __name__ == "__main__":
    main()
