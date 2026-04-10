# report/html_generator.py
import re
from datetime import datetime

def generate_html_report(report_content: str, inputs: dict) -> str:
    """
    Takes the synthesized report text and wraps it in the ConferaX HTML template.
    Matches the design spec from Opal's HTML generation step.
    """

    sections = [
        ("executive-summary", "Executive Summary"),
        ("strategy-profile", "Conference Strategy Profile"),
        ("sponsor-strategy", "Sponsor Strategy"),
        ("speaker-agenda", "Speaker and Agenda Plan"),
        ("venue-strategy", "Venue and City Strategy"),
        ("pricing-forecast", "Pricing and Attendance Forecast"),
        ("gtm-strategy", "GTM Strategy"),
        ("ops-risk", "Operations and Risk"),
        ("confidence", "Confidence and Assumptions"),
        ("learning", "Learning and Future Improvements"),
    ]

    nav_links = "\n".join([
        f'<li><a href="#{sid}" class="nav-link">{sname}</a></li>'
        for sid, sname in sections
    ])

    # Convert plain text report to HTML-friendly format
    html_content = format_report_to_html(report_content)

    current_year = datetime.now().year

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ConferaX — Conference Intelligence Report</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg: #F4F6F8;
            --cover-bg: #1A2B47;
            --text: #2D3748;
            --text-light: #718096;
            --accent: #0EA5E9;
            --accent-dark: #0284C7;
            --sidebar-bg: #ffffff;
            --sidebar-width: 260px;
            --card-bg: #ffffff;
            --border: #E2E8F0;
            --high: #10B981;
            --medium: #F59E0B;
            --low: #EF4444;
            --heading-font: 'Poppins', sans-serif;
            --body-font: 'Inter', sans-serif;
        }}

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: var(--body-font);
            background: var(--bg);
            color: var(--text);
            line-height: 1.7;
        }}

        /* ── SIDEBAR ── */
        .sidebar {{
            position: fixed;
            top: 0; left: 0;
            width: var(--sidebar-width);
            height: 100vh;
            background: var(--sidebar-bg);
            border-right: 1px solid var(--border);
            overflow-y: auto;
            z-index: 100;
            padding: 24px 0;
            box-shadow: 2px 0 12px rgba(0,0,0,0.06);
        }}

        .sidebar-logo {{
            padding: 0 24px 24px;
            border-bottom: 1px solid var(--border);
            margin-bottom: 16px;
        }}

        .sidebar-logo .brand {{
            font-family: var(--heading-font);
            font-size: 20px;
            font-weight: 800;
            color: var(--accent);
            letter-spacing: -0.5px;
        }}

        .sidebar-logo .brand span {{
            color: var(--text);
        }}

        .sidebar-subtitle {{
            font-size: 11px;
            color: var(--text-light);
            margin-top: 4px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .nav-section-title {{
            font-size: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-light);
            padding: 8px 24px 6px;
            font-weight: 600;
        }}

        .sidebar ul {{ list-style: none; }}

        .sidebar ul li a.nav-link {{
            display: block;
            padding: 9px 24px;
            color: var(--text);
            text-decoration: none;
            font-size: 13.5px;
            font-weight: 400;
            border-left: 3px solid transparent;
            transition: all 0.2s;
        }}

        .sidebar ul li a.nav-link:hover,
        .sidebar ul li a.nav-link.active {{
            color: var(--accent);
            background: rgba(14, 165, 233, 0.06);
            border-left-color: var(--accent);
            font-weight: 500;
        }}

        /* ── HAMBURGER (mobile) ── */
        .hamburger {{
            display: none;
            position: fixed;
            top: 16px; left: 16px;
            z-index: 200;
            background: var(--accent);
            border: none;
            border-radius: 8px;
            width: 40px; height: 40px;
            cursor: pointer;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 5px;
        }}

        .hamburger span {{
            width: 20px; height: 2px;
            background: white;
            border-radius: 2px;
            transition: all 0.3s;
        }}

        /* ── MAIN CONTENT ── */
        .main {{
            margin-left: var(--sidebar-width);
            min-height: 100vh;
        }}

        /* ── COVER PAGE ── */
        .cover {{
            background: linear-gradient(135deg, #1A2B47 0%, #0F1C2E 60%, #162236 100%);
            color: white;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 80px 60px;
            position: relative;
            overflow: hidden;
        }}

        .cover::before {{
            content: '';
            position: absolute;
            top: -50%; left: -50%;
            width: 200%; height: 200%;
            background: radial-gradient(circle at 30% 40%, rgba(14,165,233,0.08) 0%, transparent 60%),
                        radial-gradient(circle at 70% 60%, rgba(14,165,233,0.05) 0%, transparent 50%);
        }}

        .cover-badge {{
            background: rgba(14,165,233,0.15);
            border: 1px solid rgba(14,165,233,0.3);
            color: var(--accent);
            padding: 6px 16px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-bottom: 28px;
        }}

        .cover h1 {{
            font-family: var(--heading-font);
            font-size: clamp(36px, 5vw, 64px);
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 20px;
            letter-spacing: -1px;
        }}

        .cover h1 span {{ color: var(--accent); }}

        .cover .tagline {{
            font-size: clamp(16px, 2vw, 22px);
            color: rgba(255,255,255,0.7);
            font-weight: 300;
            margin-bottom: 48px;
            max-width: 600px;
            font-style: italic;
        }}

        .cover-meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 16px;
            justify-content: center;
            margin-bottom: 48px;
        }}

        .cover-meta-item {{
            background: rgba(255,255,255,0.08);
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 10px;
            padding: 12px 20px;
            text-align: center;
            min-width: 120px;
        }}

        .cover-meta-item .label {{
            font-size: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: rgba(255,255,255,0.5);
            margin-bottom: 4px;
        }}

        .cover-meta-item .value {{
            font-size: 14px;
            font-weight: 600;
            color: white;
        }}

        .cover-attribution {{
            position: absolute;
            bottom: 32px;
            font-size: 12px;
            color: rgba(255,255,255,0.35);
            letter-spacing: 1px;
        }}

        .cover-attribution strong {{
            color: var(--accent);
        }}

        /* ── REPORT SECTIONS ── */
        .content-wrapper {{
            max-width: 900px;
            margin: 0 auto;
            padding: 60px 48px;
        }}

        section {{
            margin-bottom: 80px;
            scroll-margin-top: 32px;
        }}

        section h2 {{
            font-family: var(--heading-font);
            font-size: 28px;
            font-weight: 700;
            color: var(--text);
            margin-bottom: 28px;
            padding-bottom: 14px;
            border-bottom: 2px solid var(--accent);
            letter-spacing: -0.3px;
        }}

        section h3 {{
            font-family: var(--heading-font);
            font-size: 18px;
            font-weight: 600;
            color: var(--text);
            margin: 28px 0 12px;
        }}

        section h4 {{
            font-size: 15px;
            font-weight: 600;
            color: var(--text-light);
            margin: 20px 0 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        p {{ margin-bottom: 14px; line-height: 1.8; }}

        ul, ol {{
            margin: 12px 0 18px 24px;
            line-height: 1.8;
        }}

        li {{ margin-bottom: 6px; }}

        /* ── TABLES ── */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0 28px;
            font-size: 14px;
            background: var(--card-bg);
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 1px 4px rgba(0,0,0,0.06);
        }}

        thead th {{
            background: var(--accent);
            color: white;
            padding: 12px 16px;
            text-align: left;
            font-weight: 600;
            font-size: 13px;
        }}

        tbody tr {{ border-bottom: 1px solid var(--border); }}
        tbody tr:last-child {{ border-bottom: none; }}
        tbody tr:nth-child(even) {{ background: rgba(14,165,233,0.03); }}
        tbody td {{ padding: 11px 16px; vertical-align: top; }}

        /* ── CONFIDENCE BADGES ── */
        .badge {{
            display: inline-block;
            padding: 3px 10px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .badge-high {{ background: rgba(16,185,129,0.12); color: var(--high); }}
        .badge-medium {{ background: rgba(245,158,11,0.12); color: var(--medium); }}
        .badge-low {{ background: rgba(239,68,68,0.12); color: var(--low); }}

        /* ── CARDS ── */
        .card {{
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 1px 4px rgba(0,0,0,0.04);
        }}

        .card.best {{
            border-left: 4px solid var(--high);
            background: rgba(16,185,129,0.02);
        }}

        .card.premium {{
            border-left: 4px solid var(--accent);
        }}

        .card.budget {{
            border-left: 4px solid var(--medium);
        }}

        .card.fallback {{
            border-left: 4px solid #94A3B8;
        }}

        /* ── CALLOUT ── */
        .callout {{
            background: rgba(14,165,233,0.06);
            border: 1px solid rgba(14,165,233,0.2);
            border-radius: 10px;
            padding: 18px 22px;
            margin: 20px 0;
            font-size: 14.5px;
        }}

        /* ── FOOTER ── */
        footer {{
            background: var(--cover-bg);
            color: rgba(255,255,255,0.5);
            text-align: center;
            padding: 32px;
            font-size: 13px;
            margin-left: 0;
        }}

        footer strong {{ color: var(--accent); }}

        /* ── RESPONSIVE ── */
        @media (max-width: 768px) {{
            .sidebar {{
                transform: translateX(-100%);
                transition: transform 0.3s;
            }}

            .sidebar.open {{ transform: translateX(0); }}

            .hamburger {{ display: flex; }}

            .main {{ margin-left: 0; }}

            .content-wrapper {{ padding: 40px 24px; }}

            .cover {{ padding: 80px 28px 60px; }}

            .cover-meta {{ gap: 10px; }}
        }}
    </style>
</head>
<body>

<!-- HAMBURGER -->
<button class="hamburger" onclick="toggleSidebar()" aria-label="Toggle navigation">
    <span></span><span></span><span></span>
</button>

<!-- SIDEBAR -->
<nav class="sidebar" id="sidebar">
    <div class="sidebar-logo">
        <div class="brand">Confera<span>X</span></div>
        <div class="sidebar-subtitle">Conference Intelligence Engine</div>
    </div>
    <div class="nav-section-title">Report Sections</div>
    <ul>
        {nav_links}
    </ul>
</nav>

<!-- MAIN -->
<div class="main">

    <!-- COVER PAGE -->
    <div class="cover">
        <div class="cover-badge">ConferaX Intelligence Report</div>
        <h1>{inputs.get('event_category', 'Conference')} <span>Summit</span></h1>
        <p class="tagline">Where Ideas Meet Execution — A Strategic Intelligence Blueprint</p>
        <div class="cover-meta">
            <div class="cover-meta-item">
                <div class="label">Category</div>
                <div class="value">{inputs.get('event_category', '—')}</div>
            </div>
            <div class="cover-meta-item">
                <div class="label">Region</div>
                <div class="value">{inputs.get('geography_region', '—')}</div>
            </div>
            <div class="cover-meta-item">
                <div class="label">Date</div>
                <div class="value">{inputs.get('event_date_range', '—')}</div>
            </div>
            <div class="cover-meta-item">
                <div class="label">Duration</div>
                <div class="value">{inputs.get('expected_duration', '—')}</div>
            </div>
            <div class="cover-meta-item">
                <div class="label">Audience</div>
                <div class="value">{inputs.get('target_audience_size', '—')}</div>
            </div>
            <div class="cover-meta-item">
                <div class="label">Format</div>
                <div class="value">{inputs.get('event_format', '—')}</div>
            </div>
        </div>
        <div class="cover-attribution">Generated by <strong>ConferaX</strong> — Autonomous Conference Intelligence Engine</div>
    </div>

    <!-- REPORT CONTENT -->
    <div class="content-wrapper">
        {html_content}
    </div>

    <footer>
        <p>&copy; {current_year} <strong>ConferaX</strong> — Autonomous Conference Intelligence Engine. All rights reserved.</p>
        <p style="margin-top:8px;">This report was generated autonomously using multi-agent AI reasoning.</p>
    </footer>
</div>

<script>
    // Sidebar toggle (mobile)
    function toggleSidebar() {{
        document.getElementById('sidebar').classList.toggle('open');
    }}

    // Active nav link on scroll
    const sections = document.querySelectorAll('section[id]');
    const navLinks = document.querySelectorAll('.nav-link');

    const observer = new IntersectionObserver((entries) => {{
        entries.forEach(entry => {{
            if (entry.isIntersecting) {{
                navLinks.forEach(link => {{
                    link.classList.remove('active');
                    if (link.getAttribute('href') === '#' + entry.target.id) {{
                        link.classList.add('active');
                    }}
                }});
            }}
        }});
    }}, {{ threshold: 0.3 }});

    sections.forEach(s => observer.observe(s));

    // Close sidebar on link click (mobile)
    navLinks.forEach(link => {{
        link.addEventListener('click', () => {{
            document.getElementById('sidebar').classList.remove('open');
        }});
    }});
</script>
</body>
</html>"""

    return html


def format_report_to_html(text: str) -> str:
    """Convert plain text report to HTML sections."""

    section_map = {
        "executive summary": ("executive-summary", "Executive Summary"),
        "conference strategy profile": ("strategy-profile", "Conference Strategy Profile"),
        "sponsor strategy": ("sponsor-strategy", "Sponsor Strategy"),
        "speaker and agenda": ("speaker-agenda", "Speaker and Agenda Plan"),
        "venue and city": ("venue-strategy", "Venue and City Strategy"),
        "pricing and attendance": ("pricing-forecast", "Pricing and Attendance Forecast"),
        "gtm strategy": ("gtm-strategy", "GTM Strategy"),
        "operations and risk": ("ops-risk", "Operations and Risk"),
        "confidence and assumptions": ("confidence", "Confidence and Assumptions"),
        "learning and future": ("learning", "Learning and Future Improvements"),
    }

    lines = text.split('\n')
    html_lines = []
    in_section = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            html_lines.append('<br>')
            continue

        lower = stripped.lower().lstrip('#').strip()

        # Check if this line matches a section header
        matched_section = None
        for key, (sid, sname) in section_map.items():
            if key in lower:
                matched_section = (sid, sname)
                break

        if matched_section:
            sid, sname = matched_section
            if in_section:
                html_lines.append('</section>')
            html_lines.append(f'<section id="{sid}">')
            html_lines.append(f'<h2>{sname}</h2>')
            in_section = True

        elif stripped.startswith('###'):
            html_lines.append(f'<h4>{stripped.lstrip("#").strip()}</h4>')
        elif stripped.startswith('##'):
            html_lines.append(f'<h3>{stripped.lstrip("#").strip()}</h3>')
        elif stripped.startswith('#'):
            html_lines.append(f'<h3>{stripped.lstrip("#").strip()}</h3>')
        elif stripped.startswith('- ') or stripped.startswith('* '):
            content = stripped[2:]
            content = apply_confidence_badges(content)
            html_lines.append(f'<li>{content}</li>')
        elif stripped[0].isdigit() and '.' in stripped[:3]:
            content = stripped
            html_lines.append(f'<li>{content}</li>')
        elif stripped.startswith('⭐') or stripped.startswith('🔵') or stripped.startswith('🟢') or stripped.startswith('🟡') or stripped.startswith('🔴'):
            html_lines.append(f'<div class="callout"><strong>{stripped}</strong></div>')
        elif stripped.startswith('**') and stripped.endswith('**'):
            html_lines.append(f'<h4>{stripped.strip("*")}</h4>')
        else:
            content = apply_confidence_badges(stripped)
            content = apply_bold(content)
            html_lines.append(f'<p>{content}</p>')

    if in_section:
        html_lines.append('</section>')

    return '\n'.join(html_lines)


def apply_confidence_badges(text: str) -> str:
    """Replace confidence labels with styled badges."""
    text = re.sub(r'\bHigh [Cc]onfidence\b', '<span class="badge badge-high">High Confidence</span>', text)
    text = re.sub(r'\bMedium [Cc]onfidence\b', '<span class="badge badge-medium">Medium Confidence</span>', text)
    text = re.sub(r'\bLow [Cc]onfidence\b', '<span class="badge badge-low">Low Confidence</span>', text)
    text = re.sub(r'\bConfidence: High\b', '<span class="badge badge-high">High</span>', text)
    text = re.sub(r'\bConfidence: Medium\b', '<span class="badge badge-medium">Medium</span>', text)
    text = re.sub(r'\bConfidence: Low\b', '<span class="badge badge-low">Low</span>', text)
    return text


def apply_bold(text: str) -> str:
    """Convert **text** to <strong>text</strong>."""
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
