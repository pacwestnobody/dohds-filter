#!/bin/sh
# Render the markdown documents to self-contained HTML pages for publishing.
set -e
cd "$(dirname "$0")/.."
css='<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: single reading column for a technical paper; wide tables scroll inside themselves */
:root { --bg:#f4f6f7; --fg:#17212b; --muted:#5a6670; --line:#c7d0d6; --panel:#ffffff; --accent:#13808c; --warn:#b8761f;
  --font-body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif; --font-mono:"IBM Plex Mono",ui-monospace,Menlo,monospace; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#10161b; --fg:#e2e8ed; --muted:#94a1ac; --line:#2b353e; --panel:#161e25; --accent:#43b9c6; --warn:#e3a650; color-scheme:dark } }
:root[data-theme="dark"] { --bg:#10161b; --fg:#e2e8ed; --muted:#94a1ac; --line:#2b353e; --panel:#161e25; --accent:#43b9c6; --warn:#e3a650; color-scheme:dark }
body { background:var(--bg); color:var(--fg); font-family:var(--font-body); font-size:16px; line-height:1.6; }
main { max-width:860px; margin:0 auto; padding-block:40px 72px; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px)); }
h1 { font-size:clamp(28px,4.4vw,40px); line-height:1.15; font-weight:600; margin:0 0 .3em; text-wrap:balance; }
h2 { font-size:22px; font-weight:600; margin:2.2em 0 .6em; padding-top:.8em; border-top:1px solid var(--line); text-wrap:balance; }
h3 { font-size:17px; font-weight:600; margin:1.6em 0 .4em; }
p, li { max-width:70ch; }
a { color:var(--accent); }
strong { font-weight:600; }
code { font-family:var(--font-mono); font-size:.88em; background:var(--panel); border:1px solid var(--line); border-radius:3px; padding:0 4px; }
blockquote { margin:1.2em 0; padding:12px 16px; border:1px solid var(--warn); border-radius:4px; background:var(--panel); }
blockquote p { margin:0; }
hr { border:0; border-top:1px solid var(--line); margin:2em 0; }
table { display:block; overflow-x:auto; border-collapse:collapse; margin:1em 0; font-size:14px; font-variant-numeric:tabular-nums; max-width:100%; }
th, td { text-align:left; padding:7px 10px; border-bottom:1px solid var(--line); vertical-align:top; }
@media print { main { max-width:none; padding:0 } table { display:table; font-size:11px } h2 { break-after:avoid } tr { break-inside:avoid } }
th { font-weight:500; color:var(--muted); font-size:12.5px; letter-spacing:.03em; text-transform:uppercase; white-space:nowrap; }
</style>'
for pair in "WHITEPAPER.md:pages/whitepaper.html:Deep-Ocean Ceramic Membrane" "ENGINEERING-REPORT.md:pages/engineering-report.html:DOHDS Filter Engineering Report" "PHASE0.md:pages/phase0.html:DOHDS Filter Phase 0 Plan"; do
  src=${pair%%:*}; rest=${pair#*:}; out=${rest%%:*}; title=${rest#*:}
  { echo "<title>$title</title>"; echo "$css"; echo "<main>"; pandoc -f gfm -t html "$src"; echo "</main>"; } > "$out"
done
