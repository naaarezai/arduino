"""
Builder script to generate kayttoonotto_ohje.pdf from kayttoonotto_ohje.md.
"""
import sys
import os
import re
import subprocess
from pathlib import Path
import markdown

WORKSPACE_ROOT = Path(r"c:\Users\nasra\Downloads\Arduino")
MD_FILE = WORKSPACE_ROOT / "kayttoonotto_ohje.md"
OUTPUT_HTML = WORKSPACE_ROOT / "kayttoonotto_ohje.html"
OUTPUT_PDF = WORKSPACE_ROOT / "kayttoonotto_ohje.pdf"
ARTIFACT_PDF = Path(r"C:\Users\nasra\.gemini\antigravity\brain\894916cf-4bf5-4eb0-adfc-eb2363913243\kayttoonotto_ohje.pdf")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def process_alerts(html: str) -> str:
    alert_types = {
        "NOTE": {"class": "callout-note", "title": "HUOMIO", "icon": "ℹ️"},
        "TIP": {"class": "callout-tip", "title": "VINKKI", "icon": "💡"},
        "IMPORTANT": {"class": "callout-important", "title": "TÄRKEÄÄ", "icon": "⭐"},
        "CAUTION": {"class": "callout-caution", "title": "VAROITUS", "icon": "⚠️"}
    }
    pattern = re.compile(r'<blockquote>\s*<p>\s*\[!(NOTE|TIP|IMPORTANT|CAUTION)\]\s*(.*?)(?:</p>\s*</blockquote>|</blockquote>)', re.DOTALL)
    def repl(m):
        atype = m.group(1)
        content = m.group(2).strip()
        info = alert_types.get(atype, alert_types["NOTE"])
        return f"""
        <div class="callout {info['class']}">
            <div class="callout-header">
                <span class="callout-icon">{info['icon']}</span>
                <span class="callout-title">{info['title']}</span>
            </div>
            <div class="callout-body">{content}</div>
        </div>
        """
    return pattern.sub(repl, html)

def build():
    with open(MD_FILE, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_body = markdown.markdown(md_text, extensions=['tables', 'fenced_code', 'nl2br'])
    html_body = process_alerts(html_body)

    full_html = f"""<!DOCTYPE html>
<html lang="fi">
<head>
    <meta charset="UTF-8">
    <title>Robot OLP Studio – Pika-asennus ja Käyttöönotto-opas</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 16mm 16mm 18mm 16mm;
            @top-right {{
                content: "ROBOT OLP STUDIO 2.2 • KÄYTTÖÖNOTTO-OPAS";
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #64748b;
                font-weight: 600;
            }}
            @bottom-right {{
                content: "Sivu " counter(page);
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #0284c7;
                font-weight: 700;
            }}
            @bottom-left {{
                content: "GitHub: naaarezai/arduino";
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #94a3b8;
            }}
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            font-size: 9.5pt;
            line-height: 1.5;
            color: #1e293b;
            background: #ffffff;
            margin: 0;
            padding: 0;
        }}

        .header-box {{
            background: linear-gradient(135deg, #090d16 0%, #111827 60%, #0369a1 100%);
            color: #ffffff;
            border-radius: 8px;
            padding: 22px 24px;
            margin-bottom: 18pt;
        }}

        .header-badge {{
            display: inline-block;
            background: rgba(56, 189, 248, 0.2);
            border: 1px solid rgba(56, 189, 248, 0.5);
            color: #38bdf8;
            padding: 3px 10px;
            border-radius: 4px;
            font-size: 8pt;
            font-weight: 700;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            margin-bottom: 8px;
        }}

        .header-title {{
            font-size: 20pt;
            font-weight: 800;
            margin: 0 0 6px 0;
            line-height: 1.2;
        }}

        .header-subtitle {{
            font-size: 10pt;
            color: #94a3b8;
            margin: 0;
            line-height: 1.4;
        }}

        h1, h2, h3, h4 {{
            color: #0f172a;
            font-weight: 700;
            page-break-after: avoid;
            break-after: avoid;
        }}

        h2 {{
            font-size: 12.5pt;
            border-bottom: 1.5px solid #e2e8f0;
            padding-bottom: 4px;
            margin-top: 14pt;
            margin-bottom: 8pt;
            color: #0369a1;
        }}

        h3 {{
            font-size: 10.5pt;
            margin-top: 10pt;
            margin-bottom: 4pt;
            color: #1e293b;
        }}

        p {{
            margin-top: 0;
            margin-bottom: 7pt;
        }}

        ul, ol {{
            margin-top: 0;
            margin-bottom: 7pt;
            padding-left: 20px;
        }}

        li {{
            margin-bottom: 2.5pt;
        }}

        code {{
            font-family: "Consolas", monospace;
            font-size: 8.5pt;
            background: #f1f5f9;
            color: #0284c7;
            padding: 2px 5px;
            border-radius: 3px;
            border: 1px solid #e2e8f0;
        }}

        pre {{
            background: #0f172a;
            color: #f8fafc;
            padding: 10px 14px;
            border-radius: 6px;
            font-family: "Consolas", monospace;
            font-size: 8.5pt;
            overflow-x: auto;
            margin-bottom: 9pt;
            border: 1px solid #1e293b;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        pre code {{
            background: transparent;
            color: inherit;
            border: none;
            padding: 0;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 8pt;
            margin-bottom: 10pt;
            font-size: 8.5pt;
            page-break-inside: avoid;
            break-inside: avoid;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            overflow: hidden;
        }}

        th {{
            background: #0f172a;
            color: #ffffff;
            font-weight: 700;
            text-align: left;
            padding: 6px 10px;
            border: 1px solid #334155;
        }}

        td {{
            padding: 5px 10px;
            border: 1px solid #e2e8f0;
            vertical-align: top;
        }}

        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        .callout {{
            border-left: 4px solid #007acc;
            background: #f0f9ff;
            border-radius: 0 6px 6px 0;
            padding: 8px 12px;
            margin: 8pt 0 10pt 0;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        .callout-header {{
            display: flex;
            align-items: center;
            gap: 6px;
            margin-bottom: 4px;
        }}

        .callout-title {{
            font-weight: 700;
            font-size: 8.5pt;
            text-transform: uppercase;
        }}

        .callout-body {{
            font-size: 8.5pt;
            color: #1e293b;
        }}

        .callout-note {{ border-left-color: #0284c7; background: #f0f9ff; }}
        .callout-note .callout-title {{ color: #0284c7; }}

        .callout-important {{ border-left-color: #8b5cf6; background: #faf5ff; }}
        .callout-important .callout-title {{ color: #7c3aed; }}

        hr {{
            border: none;
            border-top: 1px solid #e2e8f0;
            margin: 12pt 0;
        }}
    </style>
</head>
<body>
    <div class="header-box">
        <div class="header-badge">ASENNUS- JA KÄYTTÖÖNOTTO-OPAS</div>
        <div class="header-title">Robot OLP Studio & Digitaalinen Kaksonen</div>
        <div class="header-subtitle">Ohjeet GitHub-lataamiseen, Python- ja Arduino-ympäristön valmisteluun sekä ohjelmiston käynnistämiseen.</div>
    </div>

    {html_body}
</body>
</html>
"""

    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(full_html)

    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT_PDF}",
        str(OUTPUT_HTML)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0 and OUTPUT_PDF.exists():
        print(f"Generated {OUTPUT_PDF} ({OUTPUT_PDF.stat().st_size / 1024:.1f} KB)")
        with open(OUTPUT_PDF, "rb") as f_in, open(ARTIFACT_PDF, "wb") as f_out:
            f_out.write(f_in.read())
        print(f"Copied to {ARTIFACT_PDF}")

if __name__ == "__main__":
    build()
