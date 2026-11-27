"""
Professional PDF Manual Generator for Robot OLP Studio Digital Twin.
Transforms digital_twin_kayttoohje.md and all 14 UI screenshots into an executive-grade PDF manual.
"""
import sys
import os
import re
import base64
import subprocess
from pathlib import Path
import markdown

WORKSPACE_ROOT = Path(r"c:\Users\nasra\Downloads\Arduino")
MD_FILE = WORKSPACE_ROOT / "digital_twin_kayttoohje.md"
SCREENSHOTS_DIR = WORKSPACE_ROOT / "screenshots"
OUTPUT_HTML = WORKSPACE_ROOT / "digital_twin_kayttoohje.html"
OUTPUT_PDF = WORKSPACE_ROOT / "digital_twin_kayttoohje.pdf"
ARTIFACT_PDF = Path(r"C:\Users\nasra\.gemini\antigravity\brain\894916cf-4bf5-4eb0-adfc-eb2363913243\digital_twin_kayttoohje.pdf")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def image_to_base64(path: Path) -> str:
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    ext = path.suffix.lower().replace(".", "")
    mime = "image/png" if ext == "png" else f"image/{ext}"
    return f"data:{mime};base64,{data}"

def render_flowchart_html() -> str:
    """Renders a beautiful modern SVG/HTML workflow diagram for Section 12."""
    return """
    <div class="flowchart-container">
        <div class="flow-step">
            <div class="flow-num">1</div>
            <div class="flow-title">Yhdistä laite</div>
            <div class="flow-desc">Bluetooth BLE tai USB-sarjaportti (115200 baud)</div>
        </div>
        <div class="flow-arrow">➔</div>
        <div class="flow-step">
            <div class="flow-num">2</div>
            <div class="flow-title">Valitse työkalu & kappale</div>
            <div class="flow-desc">Koura / Poltin / Imukuppi & Työkappaleen asemointi</div>
        </div>
        <div class="flow-arrow">➔</div>
        <div class="flow-step">
            <div class="flow-num">3</div>
            <div class="flow-title">Ohjelmoi liikerata</div>
            <div class="flow-desc">PTP, LIN, Koura, Viive & Laviointivelho</div>
        </div>
        <div class="flow-arrow">➔</div>
        <div class="flow-step">
            <div class="flow-num">4</div>
            <div class="flow-title">Testaa simulaatiossa</div>
            <div class="flow-desc">Tarkista törmäykset, ulottuvuus & S-Curve ramppi</div>
        </div>
        <div class="flow-arrow">➔</div>
        <div class="flow-step flow-step-highlight">
            <div class="flow-num">5</div>
            <div class="flow-title">Aja fyysiselle robotille</div>
            <div class="flow-desc">Reaaliaikainen Stream to Arm tai KRL / RAPID vienti</div>
        </div>
    </div>
    """

def process_alerts(html: str) -> str:
    """Transforms GitHub alerts [!NOTE], [!TIP], etc. into luxury callout boxes."""
    alert_types = {
        "NOTE": {
            "class": "callout-note",
            "title": "HUOMIO / TEKNINEN TAUSTA",
            "icon": "ℹ️",
            "border": "#0284c7"
        },
        "TIP": {
            "class": "callout-tip",
            "title": "KÄYTTÖVINKKI & OPTIMOINTI",
            "icon": "💡",
            "border": "#10b981"
        },
        "IMPORTANT": {
            "class": "callout-important",
            "title": "TÄRKEÄÄ / HUOMIOITAVAA",
            "icon": "⭐",
            "border": "#8b5cf6"
        },
        "CAUTION": {
            "class": "callout-caution",
            "title": "TURVATOIMINTO & LAITETURVALLISUUS",
            "icon": "⚠️",
            "border": "#f59e0b"
        }
    }

    # Match blockquotes starting with [!TYPE]
    pattern = re.compile(r'<blockquote>\s*<p>\s*\[!(NOTE|TIP|IMPORTANT|CAUTION)\]\s*(.*?)(?:</p>\s*</blockquote>|</blockquote>)', re.DOTALL)

    def repl(m):
        atype = m.group(1)
        content = m.group(2).strip()
        info = alert_types.get(atype, alert_types["NOTE"])
        # Wrap any remaining paragraphs cleanly
        return f"""
        <div class="callout {info['class']}">
            <div class="callout-header">
                <span class="callout-icon">{info['icon']}</span>
                <span class="callout-title">{info['title']}</span>
            </div>
            <div class="callout-body">
                {content}
            </div>
        </div>
        """

    return pattern.sub(repl, html)

def process_images_and_captions(html: str) -> str:
    """Wraps images in styled figure cards with numbering and base64 embeds."""
    fig_counter = [1]

    # Map image paths to clean captions
    img_captions = {
        "01_full_window_program_olp.png": "Kuva 1: Program (OLP) -etäohjelmointityötila ja hierarkkinen lausekepuu",
        "02_full_window_simulation.png": "Kuva 2: Simulation-työtila, reaaliaikainen toistovalikko ja aikajanalukija",
        "03_full_window_layout_connections.png": "Kuva 3: Layout & Connections -työtila laiteohjaukseen ja liukusäädinsäätöön",
        "04_top_ribbon_workspace_bar.png": "Kuva 4: Yläpalkki (Ribbon Bar), työtilapainikkeet ja Hätä-Seis -turvatoiminto",
        "05_viewport_3d_toolbar.png": "Kuva 5: 3D-katselun työkalupalkki, kuvakulmat ja kappalekirjasto",
        "06_3d_viewport_robot_workcell.png": "Kuva 6: 3D-simulaatioympäristö, nivelvarsirobotti ja interaktiivinen työpöytä",
        "07_connection_bar.png": "Kuva 7: Yhteyspalkki (Bluetooth BLE ja USB-sarjaporttiyhteys)",
        "08_statement_tree_olp_panel.png": "Kuva 8: OLP-ohjelmointipaneeli, liikekäskyt ja laviointivelho",
        "09_simulation_player_panel.png": "Kuva 9: Simulaation toistopaneeli, nopeussäätö ja Stream to Arm -laitteistoajo",
        "10_compact_jog_panel.png": "Kuva 10: Kompakti käsiajopaneeli (Joint +/- ja karteesinen XYZ-IK)",
        "11_joint_sliders_presets.png": "Kuva 11: Nivelkohtainen liukusäädinpaneeli ja teollisuusesiasetukset (Presets)",
        "12_dialog_calibration.png": "Kuva 12: Laitteiston servokalibrointi, nollapisteviilaus ja ohjelmalliset rajat",
        "13_dialog_tool_manager.png": "Kuva 13: Työkalujen ja Tool Center Point (TCP) -offsetin hallintadialogi",
        "14_dialog_workpiece_transform.png": "Kuva 14: Työkappaleiden pöytäasemointi ja kiinnittimien säätö"
    }

    img_pattern = re.compile(r'<p>\s*<img\s+alt="([^"]*)"\s+src="([^"]+)"\s*/?>\s*</p>')

    def repl(m):
        alt = m.group(1)
        src = m.group(2)
        filename = Path(src).name
        local_path = SCREENSHOTS_DIR / filename
        b64 = image_to_base64(local_path)
        caption = img_captions.get(filename, f"Kuva {fig_counter[0]}: {alt}")
        fig_num = fig_counter[0]
        fig_counter[0] += 1

        if not b64:
            return f"<p><em>[Kuva puuttuu: {filename}]</em></p>"

        return f"""
        <div class="figure-container">
            <div class="figure-card">
                <div class="figure-topbar">
                    <span class="badge-fignum">Kuva {fig_num}</span>
                    <span class="figure-name">{alt}</span>
                </div>
                <div class="figure-img-wrap">
                    <img src="{b64}" alt="{alt}" class="doc-screenshot" />
                </div>
                <div class="figure-caption">
                    <strong>{caption}</strong>
                </div>
            </div>
        </div>
        """

    return img_pattern.sub(repl, html)

def process_math(text: str) -> str:
    """Replaces inline and block LaTeX math with elegant HTML representation."""
    # Specific equations
    text = text.replace(r'$$\text{Kesto (ms)} = 1500\text{ ms} \times \frac{100}{\text{Nopeus } \%}$$',
        '''<div class="math-block">
            <span class="math-label">Kaava 1 (Liikekesto):</span>
            <div class="math-eq">
                Kesto (ms) = 1500 ms &times; <span class="fraction"><span class="numerator">100</span><span class="denominator">Nopeus %</span></span>
            </div>
        </div>''')

    text = re.sub(r'\$Z = Z_\\text\{top\} \\rightarrow Z_0\$', '<code>Z<sub>top</sub> ➔ Z<sub>0</sub></code>', text)
    text = re.sub(r'\$Z = Z_0 \+ k \\times h\$', '<code>Z = Z<sub>0</sub> + k &times; h</code>', text)
    text = re.sub(r'\$Z_\\text\{safe\}\$', '<code>Z<sub>safe</sub></code>', text)
    text = re.sub(r'\$X, Y, Z\$-koordinaatistossa', '<code>X, Y, Z</code>-koordinaatistossa', text)
    text = re.sub(r'\$X, Y, Z\\text\{ mm\}\$', '<code>X, Y, Z (mm)</code>', text)
    text = re.sub(r'\$X, Y, Z\$', '<code>X, Y, Z</code>', text)
    text = re.sub(r'\$J_1 \\dots J_6\$', '<code>J<sub>1</sub> ... J<sub>6</sub></code>', text)
    text = re.sub(r'\$10\\% - 200\\%\$', '<code>10% - 200%</code>', text)
    text = re.sub(r'\$X/Y\$-linjausta', '<code>X / Y</code> -linjausta', text)
    text = re.sub(r'\$Z\$ arviointia', '<code>Z</code> -korkeuden arviointia', text)
    text = re.sub(r'\$R \\approx 380\\text\{ mm\}\$', '<code>R &asymp; 380 mm</code>', text)
    text = re.sub(r'\$0^\\circ = \\text\{auki\}, 180^\\circ = \\text\{kiinni\}\$', '<code>0&deg; (auki) ... 180&deg; (kiinni)</code>', text)
    text = re.sub(r'\$1.5\\text\{ s\}\$', '<code>1.5 s</code>', text)
    text = re.sub(r'\$1 - 100\\%\$', '<code>1% - 100%</code>', text)
    text = re.sub(r'\$0\.1\\times - 2\.0\\times\$', '<code>0.1&times; - 2.0&times;</code>', text)
    text = re.sub(r'\$0^\\circ \\dots 180^\\circ\$', '<code>0&deg; ... 180&deg;</code>', text)
    text = re.sub(r'\$0^\\circ \\dots 360^\\circ\$', '<code>0&deg; ... 360&deg;</code>', text)
    text = re.sub(r'\$180^\\circ - \\text\{arvo\}\$', '<code>180&deg; - arvo</code>', text)
    text = re.sub(r'\\pm 30^\\circ', '&plusmn;30&deg;', text)
    text = re.sub(r'\[90\^\\circ, 90\^\\circ, 90\^\\circ, 90\^\\circ, 90\^\\circ, 20\^\\circ\]', '[90&deg;, 90&deg;, 90&deg;, 90&deg;, 90&deg;, 20&deg;]', text)
    text = re.sub(r'6\^\\circ – 8\^\\circ', '6&deg; &ndash; 8&deg;', text)
    text = re.sub(r'60\^\\circ', '60&deg;', text)
    text = re.sub(r'15\^\\circ', '15&deg;', text)
    text = re.sub(r'90\^\\circ', '90&deg;', text)
    text = re.sub(r'\$Rot_Z\$', '<code>Rot<sub>Z</sub></code>', text)
    text = re.sub(r'\$Z = 0\$', '<code>Z = 0</code>', text)

    return text

def build_pdf_document():
    print(f"Reading markdown source from {MD_FILE}...")
    with open(MD_FILE, "r", encoding="utf-8") as f:
        md_text = f.read()

    # Pre-process math
    md_text = process_math(md_text)

    # Replace mermaid block with custom modern flowchart
    mermaid_block = re.search(r'```mermaid.*?```', md_text, re.DOTALL)
    if mermaid_block:
        flow_html = render_flowchart_html()
        md_text = md_text[:mermaid_block.start()] + flow_html + md_text[mermaid_block.end():]

    # Convert to HTML via markdown extension
    html_body = markdown.markdown(
        md_text,
        extensions=['tables', 'fenced_code', 'toc', 'nl2br']
    )

    # Post-process alerts and images
    html_body = process_alerts(html_body)
    html_body = process_images_and_captions(html_body)

    # Build complete HTML with professional styling
    full_html = f"""<!DOCTYPE html>
<html lang="fi">
<head>
    <meta charset="UTF-8">
    <title>Robot OLP Studio – Digitaalisen Kaksosen Käyttöohje</title>
    <style>
        @page {{
            size: A4 portrait;
            margin: 18mm 16mm 20mm 16mm;
            @top-right {{
                content: "ROBOT OLP STUDIO 2.2";
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #888888;
                font-weight: 600;
                letter-spacing: 0.5px;
            }}
            @bottom-left {{
                content: "Digitaalisen Kaksosen ja Etäohjelmoinnin Käsikirja";
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #888888;
            }}
            @bottom-right {{
                content: "Sivu " counter(page);
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                font-size: 8pt;
                color: #007acc;
                font-weight: 700;
            }}
        }}

        @page:first {{
            margin: 0;
            @top-right {{ content: normal; }}
            @bottom-left {{ content: normal; }}
            @bottom-right {{ content: normal; }}
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            font-size: 10pt;
            line-height: 1.55;
            color: #1f2937;
            background: #ffffff;
            margin: 0;
            padding: 0;
        }}

        /* COVER PAGE */
        .cover-page {{
            page-break-after: always;
            height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            background: linear-gradient(135deg, #090d16 0%, #111827 50%, #1e1b4b 100%);
            color: #ffffff;
            padding: 60px 45px 50px 45px;
            position: relative;
            overflow: hidden;
        }}

        .cover-top {{
            position: relative;
            z-index: 2;
        }}

        .cover-logo-badge {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(0, 122, 204, 0.2);
            border: 1px solid rgba(56, 189, 248, 0.4);
            border-radius: 6px;
            padding: 6px 14px;
            font-size: 10pt;
            font-weight: 700;
            color: #38bdf8;
            letter-spacing: 1px;
            text-transform: uppercase;
            margin-bottom: 30px;
        }}

        .cover-title {{
            font-size: 32pt;
            font-weight: 900;
            line-height: 1.15;
            letter-spacing: -0.5px;
            margin: 0 0 14px 0;
            background: linear-gradient(90deg, #ffffff 0%, #cbd5e1 50%, #38bdf8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .cover-subtitle {{
            font-size: 14pt;
            color: #94a3b8;
            line-height: 1.45;
            max-width: 650px;
            margin: 0 0 35px 0;
            font-weight: 400;
        }}

        .cover-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 40px;
        }}

        .cover-tag {{
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 4px;
            padding: 5px 12px;
            font-size: 8.5pt;
            color: #e2e8f0;
            font-weight: 600;
        }}

        .cover-features-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 20px;
            margin-top: auto;
            margin-bottom: 30px;
        }}

        .feature-box {{
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}

        .feature-box-title {{
            font-size: 10pt;
            font-weight: 700;
            color: #38bdf8;
        }}

        .feature-box-desc {{
            font-size: 8.5pt;
            color: #94a3b8;
            line-height: 1.35;
        }}

        .cover-footer {{
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            padding-top: 18px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 9pt;
            color: #94a3b8;
        }}

        .cover-footer-left strong {{
            color: #ffffff;
        }}

        /* CONTENT STYLING */
        .content-container {{
            padding: 0 5px;
        }}

        h1, h2, h3, h4 {{
            color: #0f172a;
            font-weight: 700;
            page-break-after: avoid;
            break-after: avoid;
        }}

        h1 {{
            font-size: 18pt;
            border-bottom: 2px solid #007acc;
            padding-bottom: 6px;
            margin-top: 24pt;
            margin-bottom: 12pt;
        }}

        h2 {{
            font-size: 14pt;
            border-bottom: 1.5px solid #e2e8f0;
            padding-bottom: 4px;
            margin-top: 20pt;
            margin-bottom: 10pt;
            color: #0369a1;
        }}

        h3 {{
            font-size: 11.5pt;
            margin-top: 14pt;
            margin-bottom: 6pt;
            color: #1e293b;
        }}

        p {{
            margin-top: 0;
            margin-bottom: 8pt;
            text-align: justify;
        }}

        ul, ol {{
            margin-top: 0;
            margin-bottom: 8pt;
            padding-left: 20px;
        }}

        li {{
            margin-bottom: 3pt;
        }}

        code {{
            font-family: "Consolas", "Courier New", monospace;
            font-size: 9pt;
            background: #f1f5f9;
            color: #0369a1;
            padding: 2px 5px;
            border-radius: 3px;
            border: 1px solid #e2e8f0;
        }}

        pre {{
            background: #18181b;
            color: #f4f4f5;
            padding: 12px;
            border-radius: 6px;
            font-family: "Consolas", monospace;
            font-size: 8.5pt;
            overflow-x: auto;
            margin-bottom: 12pt;
            border: 1px solid #27272a;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        /* TABLES */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 10pt;
            margin-bottom: 14pt;
            font-size: 8.5pt;
            page-break-inside: avoid;
            break-inside: avoid;
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid #cbd5e1;
        }}

        th {{
            background: #0f172a;
            color: #ffffff;
            font-weight: 700;
            text-align: left;
            padding: 7px 10px;
            border: 1px solid #334155;
            font-size: 8.5pt;
        }}

        td {{
            padding: 6px 10px;
            border: 1px solid #e2e8f0;
            vertical-align: top;
        }}

        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}

        /* FIGURE CARDS */
        .figure-container {{
            margin: 14pt 0 16pt 0;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        .figure-card {{
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            background: #ffffff;
            overflow: hidden;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.06);
        }}

        .figure-topbar {{
            background: #f1f5f9;
            border-bottom: 1px solid #e2e8f0;
            padding: 5px 10px;
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 8.5pt;
        }}

        .badge-fignum {{
            background: #007acc;
            color: #ffffff;
            font-weight: 700;
            padding: 2px 7px;
            border-radius: 3px;
            font-size: 7.5pt;
            text-transform: uppercase;
        }}

        .figure-name {{
            font-weight: 600;
            color: #334155;
        }}

        .figure-img-wrap {{
            text-align: center;
            background: #181818;
            padding: 6px;
        }}

        .doc-screenshot {{
            max-width: 100%;
            height: auto;
            max-height: 480px;
            display: block;
            margin: 0 auto;
            border-radius: 3px;
        }}

        .figure-caption {{
            padding: 6px 12px;
            font-size: 8.5pt;
            color: #475569;
            background: #f8fafc;
            border-top: 1px solid #e2e8f0;
        }}

        /* CALLOUT ALERT BOXES */
        .callout {{
            border-left: 4px solid #007acc;
            background: #f0f9ff;
            border-radius: 0 6px 6px 0;
            padding: 10px 14px;
            margin: 10pt 0 12pt 0;
            page-break-inside: avoid;
            break-inside: avoid;
            border-top: 1px solid rgba(0,0,0,0.05);
            border-right: 1px solid rgba(0,0,0,0.05);
            border-bottom: 1px solid rgba(0,0,0,0.05);
        }}

        .callout-header {{
            display: flex;
            align-items: center;
            gap: 6px;
            margin-bottom: 5px;
        }}

        .callout-icon {{
            font-size: 11pt;
        }}

        .callout-title {{
            font-weight: 700;
            font-size: 9pt;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .callout-body {{
            font-size: 9pt;
            color: #1e293b;
            line-height: 1.45;
        }}

        .callout-note {{
            border-left-color: #0284c7;
            background: #f0f9ff;
        }}
        .callout-note .callout-title {{ color: #0284c7; }}

        .callout-tip {{
            border-left-color: #10b981;
            background: #f0fdf4;
        }}
        .callout-tip .callout-title {{ color: #059669; }}

        .callout-important {{
            border-left-color: #8b5cf6;
            background: #faf5ff;
        }}
        .callout-important .callout-title {{ color: #7c3aed; }}

        .callout-caution {{
            border-left-color: #f59e0b;
            background: #fffbeb;
        }}
        .callout-caution .callout-title {{ color: #d97706; }}

        /* MATH STYLING */
        .math-block {{
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 6px;
            padding: 10px 16px;
            margin: 10pt 0;
            display: flex;
            align-items: center;
            justify-content: space-between;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        .math-label {{
            font-size: 8pt;
            font-weight: 700;
            color: #64748b;
            text-transform: uppercase;
        }}

        .math-eq {{
            font-size: 11pt;
            font-weight: 700;
            color: #0f172a;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }}

        .fraction {{
            display: inline-flex;
            flex-direction: column;
            vertical-align: middle;
            text-align: center;
            font-size: 9pt;
            margin: 0 4px;
        }}

        .numerator {{
            border-bottom: 1.5px solid #0f172a;
            padding-bottom: 1px;
        }}

        .denominator {{
            padding-top: 1px;
        }}

        /* FLOWCHART STYLING */
        .flowchart-container {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 6px;
            background: #0f172a;
            border-radius: 8px;
            padding: 14px 10px;
            margin: 14pt 0;
            page-break-inside: avoid;
            break-inside: avoid;
        }}

        .flow-step {{
            flex: 1;
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 6px;
            padding: 8px;
            text-align: center;
            color: #ffffff;
        }}

        .flow-step-highlight {{
            background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
            border-color: #38bdf8;
        }}

        .flow-num {{
            display: inline-block;
            background: rgba(255, 255, 255, 0.2);
            color: #ffffff;
            width: 18px;
            height: 18px;
            line-height: 18px;
            border-radius: 50%;
            font-size: 7.5pt;
            font-weight: 800;
            margin-bottom: 4px;
        }}

        .flow-title {{
            font-size: 8.5pt;
            font-weight: 700;
            margin-bottom: 2px;
            line-height: 1.2;
        }}

        .flow-desc {{
            font-size: 6.5pt;
            color: #94a3b8;
            line-height: 1.2;
        }}

        .flow-arrow {{
            color: #38bdf8;
            font-size: 12pt;
            font-weight: 900;
        }}

        /* HR DIVIDERS */
        hr {{
            border: none;
            border-top: 1px solid #e2e8f0;
            margin: 16pt 0;
        }}
    </style>
</head>
<body>

    <!-- COVER PAGE -->
    <div class="cover-page">
        <div class="cover-top">
            <div class="cover-logo-badge">
                <span>⚡ ROBOT OLP STUDIO</span>
                <span>•</span>
                <span>DIGITAALINEN KAKSONEN</span>
            </div>
            <h1 class="cover-title">6-DOF Teollisuusrobotin OLP-ohjelmointi & Simulaatio</h1>
            <p class="cover-subtitle">Kattava tekninen käyttöohje, laitteistoarkkitehtuuri, kinematiikka, S-Curve -liikeratageneraattori sekä laviointi- ja pinoamisautomaatio.</p>

            <div class="cover-tags">
                <span class="cover-tag">Python 3.10+ / PyQt5</span>
                <span class="cover-tag">PyVista 3D Engine</span>
                <span class="cover-tag">Arduino C++ / ESP32</span>
                <span class="cover-tag">Bluetooth Low Energy (BLE)</span>
                <span class="cover-tag">USB Sarjaväylä 115200</span>
                <span class="cover-tag">KUKA KRL & ABB RAPID</span>
                <span class="cover-tag">Forward & Inverse Kinematics</span>
            </div>
        </div>

        <div class="cover-features-grid">
            <div class="feature-box">
                <span class="feature-box-title">🏢 Offline Programming (OLP)</span>
                <span class="feature-box-desc">Täysi Visual Components -tyylinen lausekepuu, PTP- ja LIN-liikeradat, työkalukomennot ja koodivienti suoraan tuotantoroboteille.</span>
            </div>
            <div class="feature-box">
                <span class="feature-box-title">📦 Laviointi & Pinoamisvelho</span>
                <span class="feature-box-desc">Automatisoitu kuutioiden pinoaminen, purkaminen ja tornien siirto dynaamisella turvakorkeuden Z<sub>safe</sub> laskennalla.</span>
            </div>
            <div class="feature-box">
                <span class="feature-box-title">🌊 Pehmeä S-Curve Moottorinohjaus</span>
                <span class="feature-box-desc">Tasainen kiihtyvyys- ja jarrutusramppi sekä 6-akselinen synkronoitu moninivelajo ilman tärähdyksiä.</span>
            </div>
            <div class="feature-box">
                <span class="feature-box-title">🎯 3D Snap & Koordinaatistot</span>
                <span class="feature-box-desc">Pintojen särmiin kohdistuva Snap TCP, 3D-interaktiivinen Gizmo sekä CAD-kappaleiden (.stl) reaaliaikainen törmäystarkastelu.</span>
            </div>
        </div>

        <div class="cover-footer">
            <div class="cover-footer-left">
                <strong>Robot OLP Studio (6-DOF Industrial Twin)</strong> | Käyttöohje & Järjestelmäkäsikirja
            </div>
            <div class="cover-footer-right">
                Versio 2.2 &bull; Marraskuu 2026
            </div>
        </div>
    </div>

    <!-- MAIN BODY -->
    <div class="content-container">
        {html_body}
    </div>

</body>
</html>
"""

    print(f"Writing polished HTML document to {OUTPUT_HTML}...")
    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(full_html)
    print("HTML created successfully.")

    # Convert HTML to PDF using Chrome Headless
    print(f"Generating PDF using Chrome headless...")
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
    if res.returncode != 0:
        print(f"Chrome error: {res.stderr}")
        return False

    if not OUTPUT_PDF.exists():
        print("ERROR: PDF was not generated!")
        return False

    pdf_size_mb = OUTPUT_PDF.stat().st_size / (1024 * 1024)
    print(f"SUCCESS: Generated {OUTPUT_PDF} ({pdf_size_mb:.2f} MB)")

    # Also save to artifact directory
    ARTIFACT_PDF.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PDF, "rb") as f_in, open(ARTIFACT_PDF, "wb") as f_out:
        f_out.write(f_in.read())
    print(f"Copied to artifact directory: {ARTIFACT_PDF}")

    return True

if __name__ == "__main__":
    ok = build_pdf_document()
    if not ok:
        sys.exit(1)
