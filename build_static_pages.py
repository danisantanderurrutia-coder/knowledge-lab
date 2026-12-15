# build_static_pages.py
# Genera index.html estático autocontenido para GitHub Pages con soporte completo
# de Modo Claro (Paper) / Modo Oscuro (Monolith), Carrusel con Trackpad,
# Simuladores HTML5 Canvas (Wheeler, Planck/GUP, Dirac, Feynman) y Gráficos Plotly.js.

import json
import html
from pathlib import Path
from components_fisica import (
    get_wheeler_sim_html,
    get_planck_sim_html,
    get_dirac_sim_html,
    get_propagator_sim_html,
)
from latent_dynamics_module import get_latent_dynamics_assets
from statistics_methods_module import get_statistics_methods_assets
from historical_milestones_data import HISTORICAL_ERAS, HISTORICAL_MILESTONES


# Pre-generamos los HTML de los 4 simuladores en versión clara y oscura para inyectarlos en iframes srcdoc
SIMS = {
    "wheeler_light": get_wheeler_sim_html(is_light=True),
    "wheeler_dark": get_wheeler_sim_html(is_light=False),
    "planck_light": get_planck_sim_html(is_light=True),
    "planck_dark": get_planck_sim_html(is_light=False),
    "dirac_light": get_dirac_sim_html(is_light=True),
    "dirac_dark": get_dirac_sim_html(is_light=False),
    "prop_light": get_propagator_sim_html(is_light=True),
    "prop_dark": get_propagator_sim_html(is_light=False),
}

index_html = """<!DOCTYPE html>
<html lang="es" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">
  <title>SCIENCE LAB · Física Teórica, Estadística & Métodos</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64' fill='none'%3E%3Crect width='64' height='64' rx='14' fill='%230F172A'/%3E%3Cellipse cx='32' cy='32' rx='24' ry='11' transform='rotate(-28 32 32)' stroke='%2338BDF8' stroke-width='2.8'/%3E%3Cpath d='M10 40 C19 40 23 17 32 17 C41 17 45 40 54 40' stroke='%23F8FAFC' stroke-width='3.2' stroke-linecap='round'/%3E%3Ccircle cx='32' cy='17' r='3.2' fill='%2338BDF8'/%3E%3C/svg%3E">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
  <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
  <link id="prism-theme-css" rel="stylesheet" href="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/themes/prism.min.css">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/plugins/line-numbers/prism-line-numbers.min.css">
  <script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/prism.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-python.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-json.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-typescript.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/plugins/line-numbers/prism-line-numbers.min.js"></script>
  <style>
    :root[data-theme="light"] {{
      --bg-app: #F8FAFC;
      --bg-gradient: radial-gradient(circle at 50% 0%, rgba(2, 132, 199, 0.04) 0%, transparent 60%), linear-gradient(180deg, #FAFBFD 0%, #F1F5F9 100%);
      --bg-card: #FFFFFF;
      --bg-subtle: #F8FAFC;
      --bg-track: #F1F5F9;
      --bg-pill-group: #E2E8F0;
      --border-pill-group: #CBD5E1;
      --pill-active-bg: #0F172A;
      --pill-active-text: #FFFFFF;
      --pill-inactive-text: #475569;
      --border-card: #E2E8F0;
      --shadow-card: 0 4px 20px rgba(15, 23, 42, 0.04);
      --text-primary: #0F172A;
      --text-secondary: #334155;
      --text-muted: #64748B;
      --accent: #0284C7;
      --accent-soft: #E0F2FE;
      --accent-text: #0369A1;
      --quote-bg: #F8FAFC;
      --quote-border: #0F172A;
      --note-bg: #F0F9FF;
      --note-border: #0284C7;
      --note-text: #0369A1;
      --btn-primary-bg: #0F172A;
      --btn-primary-text: #FFFFFF;
      --btn-sec-bg: #FFFFFF;
      --btn-sec-text: #334155;
      --btn-sec-border: #CBD5E1;
    }}

    :root[data-theme="dark"] {{
      --bg-app: #04070D;
      --bg-gradient: radial-gradient(circle at 50% 0%, rgba(56, 189, 248, 0.08) 0%, transparent 55%), linear-gradient(180deg, #04070D 0%, #070C16 100%);
      --bg-card: rgba(8, 13, 24, 0.85);
      --bg-subtle: rgba(12, 19, 34, 0.72);
      --bg-track: rgba(5, 9, 17, 0.78);
      --bg-pill-group: rgba(9, 14, 24, 0.85);
      --border-pill-group: rgba(255, 255, 255, 0.09);
      --pill-active-bg: #FFFFFF;
      --pill-active-text: #090D16;
      --pill-inactive-text: #94A3B8;
      --border-card: rgba(255, 255, 255, 0.09);
      --shadow-card: 0 14px 38px rgba(0, 0, 0, 0.55);
      --text-primary: #F8FAFC;
      --text-secondary: #CBD5E1;
      --text-muted: #94A3B8;
      --accent: #38BDF8;
      --accent-soft: rgba(56, 189, 248, 0.14);
      --accent-text: #7DD3FC;
      --quote-bg: rgba(255, 255, 255, 0.03);
      --quote-border: #38BDF8;
      --note-bg: rgba(56, 189, 248, 0.07);
      --note-border: #38BDF8;
      --note-text: #E2E8F0;
      --btn-primary-bg: #F8FAFC;
      --btn-primary-text: #090D16;
      --btn-sec-bg: rgba(15, 23, 42, 0.7);
      --btn-sec-text: #CBD5E1;
      --btn-sec-border: rgba(255, 255, 255, 0.12);
    }}

    :root[data-theme="starry"] {{
      --bg-app: #060d19;
      --bg-gradient:
        radial-gradient(circle at 85% 15%, rgba(254, 240, 138, 0.14) 0%, transparent 40%),
        radial-gradient(circle at 20% 25%, rgba(56, 189, 248, 0.16) 0%, transparent 48%),
        linear-gradient(180deg, #060d19 0%, #0d1b2a 50%, #050a14 100%);
      --bg-card: rgba(8, 16, 30, 0.68);
      --bg-subtle: rgba(13, 25, 44, 0.62);
      --bg-track: rgba(5, 11, 22, 0.66);
      --bg-pill-group: rgba(8, 16, 30, 0.78);
      --border-pill-group: rgba(253, 224, 71, 0.38);
      --pill-active-bg: #FDE047;
      --pill-active-text: #090D16;
      --pill-inactive-text: #E2E8F0;
      --border-card: rgba(253, 224, 71, 0.28);
      --shadow-card: 0 14px 38px rgba(0, 0, 0, 0.68), 0 0 24px rgba(56, 189, 248, 0.14);
      --text-primary: #F8FAFC;
      --text-secondary: #E2E8F0;
      --text-muted: #93C5FD;
      --accent: #FDE047;
      --accent-soft: rgba(253, 224, 71, 0.16);
      --accent-text: #FDE047;
      --quote-bg: rgba(253, 224, 71, 0.07);
      --quote-border: #FDE047;
      --note-bg: rgba(56, 189, 248, 0.14);
      --note-border: #38BDF8;
      --note-text: #F8FAFC;
      --btn-primary-bg: #FDE047;
      --btn-primary-text: #090D16;
      --btn-sec-bg: rgba(13, 27, 42, 0.76);
      --btn-sec-text: #FDE047;
      --btn-sec-border: rgba(253, 224, 71, 0.42);
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background-color: var(--bg-app);
      background-image: var(--bg-gradient);
      background-size: cover;
      background-position: center;
      background-attachment: fixed;
      color: var(--text-primary);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      min-height: 100vh;
      padding: 18px 28px 60px 28px;
      overflow-x: hidden;
      transition: background-color 0.25s ease, color 0.25s ease;
    }}
    :root[data-theme="starry"] .paper-masthead,
    :root[data-theme="starry"] .carousel-shell,
    :root[data-theme="starry"] .paper-prose-card,
    :root[data-theme="starry"] .lab-portal-card,
    :root[data-theme="starry"] .forcing-bar,
    :root[data-theme="starry"] .metric-card,
    :root[data-theme="starry"] .segmented-group {{
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
    }}
    #starry-fluid-canvas {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      pointer-events: none;
      z-index: 0;
      display: none;
    }}
    :root[data-theme="starry"] #starry-fluid-canvas {{
      display: block;
    }}
    .container {{
      max-width: 1280px;
      margin: 0 auto;
      position: relative;
      z-index: 1;
    }}
    .starry-square-btn {{
      width: 36px;
      height: 36px;
      border-radius: 10px;
      background: url("starry_night.jpg") center/cover no-repeat;
      border: 1.5px solid var(--border-pill-group);
      cursor: pointer;
      transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
      flex-shrink: 0;
    }}
    .starry-square-btn:hover {{
      transform: scale(1.07);
      border-color: #FDE047;
      box-shadow: 0 0 12px rgba(253, 224, 71, 0.5);
    }}
    .starry-square-btn.active {{
      border: 2px solid #FDE047;
      box-shadow: 0 0 16px rgba(253, 224, 71, 0.85);
      transform: scale(1.07);
    }}

    /* TOP HEADER */
    .top-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 14px;
      padding-bottom: 14px;
      margin-bottom: 18px;
      border-bottom: 1px solid var(--border-card);
      position: relative;
      z-index: 60;
    }}

    /* HERO CABECERA FULL-BLEED */
    .lab-hero {{
      background: #04070D url("hero_banner.jpg") right center / cover no-repeat;
      border-top: 1px solid rgba(56, 189, 248, 0.22);
      border-bottom: 1px solid rgba(56, 189, 248, 0.22);
      border-radius: 0;
      width: 100vw;
      margin-left: calc(50% - 50vw);
      margin-right: calc(50% - 50vw);
      padding: 56px 28px;
      margin-bottom: 20px;
      box-shadow: 0 20px 50px rgba(4, 7, 13, 0.28);
      display: flex;
      align-items: center;
      position: relative;
      overflow: hidden;
      min-height: 410px;
    }}
    .lab-hero::before {{
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(95deg, rgba(4, 7, 13, 0.92) 0%, rgba(4, 7, 13, 0.72) 42%, rgba(4, 7, 13, 0.05) 100%);
      pointer-events: none;
    }}
    .lab-hero-inner {{
      width: 100%;
      max-width: 1380px;
      margin: 0 auto;
      position: relative;
      z-index: 1;
    }}
    .lab-hero-copy {{
      max-width: 600px;
    }}
    .lab-hero-badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 5px 13px;
      border-radius: 999px;
      background: rgba(56, 189, 248, 0.14);
      border: 1px solid rgba(56, 189, 248, 0.35);
      color: #7DD3FC;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.10em;
      text-transform: uppercase;
      margin-bottom: 14px;
    }}
    .lab-hero-title {{
      font-size: clamp(40px, 5.6vw, 66px);
      font-weight: 900;
      line-height: 0.98;
      letter-spacing: -0.04em;
      background: linear-gradient(135deg, #FFFFFF 0%, #BAE6FD 55%, #38BDF8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      margin: 0 0 10px 0;
    }}
    .lab-hero-subtitle {{
      font-size: clamp(16px, 1.8vw, 21px);
      font-weight: 700;
      color: #E2E8F0;
      margin: 0 0 12px 0;
      letter-spacing: -0.015em;
    }}
    .lab-hero-desc {{
      font-size: 14.5px;
      line-height: 1.65;
      color: #94A3B8;
      margin: 0 0 22px 0;
      max-width: 560px;
    }}
    .lab-hero-actions {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .lab-hero-cta {{
      padding: 11px 20px;
      border-radius: 11px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      border: 1px solid transparent;
      text-decoration: none;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }}
    .lab-hero-cta:hover {{ transform: translateY(-2px); }}
    .lab-hero-cta.primary {{
      background: #38BDF8;
      color: #04070D;
      box-shadow: 0 6px 20px rgba(56, 189, 248, 0.35);
    }}
    .lab-hero-cta.secondary {{
      background: rgba(15, 23, 42, 0.72);
      color: #F8FAFC;
      border-color: rgba(255, 255, 255, 0.22);
      backdrop-filter: blur(8px);
    }}
    .lab-hero-panel {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      box-shadow: var(--shadow-card);
      border-radius: 16px;
      padding: 18px 22px;
      margin-bottom: 24px;
      display: grid;
      grid-template-columns: minmax(260px, auto) 1fr;
      gap: 24px;
      align-items: center;
    }}
    .lab-hero-stats {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      padding-right: 24px;
      border-right: 1px solid var(--border-card);
      text-align: center;
    }}
    .lab-hero-stat-num {{
      font-size: 22px;
      font-weight: 900;
      color: var(--accent);
    }}
    .lab-hero-stat-lbl {{
      font-size: 11px;
      color: var(--text-muted);
      font-weight: 600;
    }}
    .lab-hero-pills {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
    }}
    .lab-hero-pill {{
      background: var(--bg-subtle);
      border: 1px solid var(--border-card);
      border-radius: 10px;
      padding: 9px 12px;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--text-primary);
      cursor: pointer;
      text-align: left;
      transition: border-color 0.15s ease, transform 0.15s ease, background 0.15s ease;
    }}
    .lab-hero-pill:hover {{
      border-color: var(--accent);
      background: var(--accent-soft);
      transform: translateY(-1px);
    }}
    @media (max-width: 900px) {{
      .lab-hero {{ padding: 36px 20px; min-height: 300px; }}
      .lab-hero::before {{
        background: linear-gradient(180deg, rgba(4, 7, 13, 0.88) 0%, rgba(4, 7, 13, 0.68) 60%, rgba(4, 7, 13, 0.85) 100%);
      }}
      .lab-hero-panel {{ grid-template-columns: 1fr; gap: 16px; }}
      .lab-hero-stats {{ padding-right: 0; padding-bottom: 14px; border-right: none; border-bottom: 1px solid var(--border-card); }}
      .lab-hero-pills {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    }}
    .top-right-cluster {{
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }}
    .brand {{
      display: inline-flex;
      align-items: baseline;
      gap: 8px;
      cursor: pointer;
      padding: 6px 10px;
      margin: -6px -10px;
      border-radius: 10px;
      transition: background 0.18s ease, transform 0.18s ease;
      user-select: none;
    }}
    .brand:hover {{
      background: var(--bg-pill-group);
    }}
    .brand:hover .brand-logo {{
      color: var(--accent);
    }}
    .brand-logo {{
      font-size: 14px;
      font-weight: 800;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--text-primary);
      transition: color 0.18s ease;
    }}
    .brand-sub {{
      font-size: 12px;
      color: var(--text-muted);
      font-weight: 500;
    }}

    /* MENÚ A + B (CARRUSEL ‹ › + MEGA-MENÚ DESPLEGABLE) */
    .nav-hybrid-wrap {{
      position: relative;
      display: inline-flex;
      align-items: center;
    }}
    .nav-hybrid-pill {{
      display: inline-flex;
      align-items: center;
      background: var(--bg-pill-group);
      border: 1px solid var(--border-pill-group);
      border-radius: 12px;
      padding: 3px;
      gap: 2px;
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
    }}
    .nav-carousel-arrow {{
      width: 30px;
      height: 30px;
      border: none;
      border-radius: 9px;
      background: transparent;
      color: var(--text-secondary);
      font-size: 16px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.16s ease;
    }}
    .nav-carousel-arrow:hover {{
      background: var(--bg-card);
      color: var(--accent);
    }}
    .nav-dropdown-trigger {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--bg-card);
      color: var(--text-primary);
      border: 1px solid var(--border-card);
      border-radius: 9px;
      padding: 6px 14px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.18s ease;
      white-space: nowrap;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);
    }}
    .nav-dropdown-trigger:hover {{
      border-color: var(--accent);
      color: var(--accent);
    }}
    .nav-dropdown-trigger.in-division {{
      background: var(--pill-active-bg);
      color: var(--pill-active-text);
      border-color: transparent;
    }}
    .nav-dropdown-trigger.in-division:hover {{
      color: var(--pill-active-text);
      opacity: 0.92;
    }}
    .nav-chev {{
      font-size: 11px;
      opacity: 0.75;
      transition: transform 0.2s ease;
    }}
    .nav-hybrid-wrap.open .nav-chev {{
      transform: rotate(180deg);
    }}
    .nav-dropdown-menu {{
      display: none;
      position: absolute;
      top: calc(100% + 10px);
      right: 0;
      left: auto;
      width: 560px;
      max-width: calc(100vw - 32px);
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 16px;
      padding: 12px;
      box-shadow: 0 18px 42px rgba(15, 23, 42, 0.18);
      backdrop-filter: blur(18px);
      z-index: 120;
    }}
    .nav-hybrid-wrap.open .nav-dropdown-menu {{
      display: block;
    }}
    .nav-dropdown-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 2px 6px 10px 6px;
      margin-bottom: 8px;
      border-bottom: 1px solid var(--border-card);
      font-size: 10.5px;
      font-weight: 800;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--text-muted);
    }}
    .nav-dropdown-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 8px;
    }}
    @media (max-width: 620px) {{
      .nav-dropdown-grid {{ grid-template-columns: 1fr; }}
    }}
    .nav-drop-item {{
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 12px;
      border: 1px solid transparent;
      background: var(--bg-subtle);
      color: var(--text-primary);
      text-align: left;
      cursor: pointer;
      transition: all 0.16s ease;
    }}
    .nav-drop-item:hover {{
      border-color: var(--accent);
      background: var(--accent-soft);
      transform: translateY(-1px);
    }}
    .nav-drop-item.active {{
      border-color: var(--accent);
      background: var(--accent-soft);
      box-shadow: inset 0 0 0 1px var(--accent);
    }}
    .nav-drop-icon {{
      font-size: 20px;
      line-height: 1.2;
      flex-shrink: 0;
    }}
    .nav-drop-title {{
      font-size: 13px;
      font-weight: 800;
      color: var(--text-primary);
      margin-bottom: 2px;
    }}
    .nav-drop-sub {{
      font-size: 11px;
      color: var(--text-muted);
      line-height: 1.35;
    }}

    /* SEGMENTED CONTROLS */
    .segmented-group {{
      display: inline-flex;
      flex-wrap: wrap;
      gap: 4px;
      background: var(--bg-pill-group);
      border: 1px solid var(--border-pill-group);
      border-radius: 12px;
      padding: 4px;
    }}
    .seg-btn {{
      background: transparent;
      color: var(--pill-inactive-text);
      border: none;
      border-radius: 8px;
      padding: 7px 14px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
      white-space: nowrap;
    }}
    .seg-btn:hover {{
      color: var(--text-primary);
    }}
    .seg-btn.active {{
      background: var(--pill-active-bg);
      color: var(--pill-active-text);
      font-weight: 700;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    }}

    /* MASTHEAD */
    .paper-masthead {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 16px;
      padding: 28px 34px 24px 34px;
      margin-bottom: 18px;
      box-shadow: var(--shadow-card);
    }}
    .paper-pretitle {{
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--accent);
      margin-bottom: 8px;
    }}
    .paper-headline {{
      font-size: 28px;
      font-weight: 800;
      line-height: 1.22;
      letter-spacing: -0.025em;
      color: var(--text-primary);
      margin-bottom: 12px;
    }}
    .paper-byline {{
      font-size: 13px;
      color: var(--text-muted);
      padding: 10px 0;
      margin-bottom: 14px;
      border-top: 1px solid var(--border-card);
      border-bottom: 1px solid var(--border-card);
    }}
    .paper-byline b {{ color: var(--text-primary); }}
    .paper-abstract {{
      background: var(--bg-subtle);
      border-left: 3px solid var(--accent);
      border-radius: 0 10px 10px 0;
      padding: 14px 18px;
      font-size: 14.5px;
      line-height: 1.72;
      color: var(--text-secondary);
    }}
    .paper-abstract b {{ color: var(--text-primary); }}

    /* CARRUSEL HORIZONTAL SUPERIOR (ANTES DE LAS DOS COLUMNAS) */
    .carousel-shell {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 18px;
      padding: 18px 20px 16px 20px;
      box-shadow: var(--shadow-card);
      margin-bottom: 24px;
      position: relative;
    }}
    .carousel-topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 12px;
    }}
    .carousel-counter {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent-text);
    }}
    .pad-hint {{
      font-size: 12px;
      color: var(--text-muted);
      background: var(--bg-track);
      border: 1px solid var(--border-card);
      padding: 5px 12px;
      border-radius: 999px;
      font-weight: 500;
    }}
    .year-nodes-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
      margin-bottom: 14px;
      padding: 6px 8px;
      background: var(--bg-track);
      border: 1px solid var(--border-card);
      border-radius: 12px;
      overflow-x: auto;
      scrollbar-width: none;
    }}
    .year-nodes-bar::-webkit-scrollbar {{ display: none; }}
    /* CHIPS DE ERAS ORDENADOS Y LÍNEA DEL TIEMPO NO LINEAL CON PUNTOS AZULES RESPLANDECIENTES */
    .timeline-controls-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }}
    .timeline-search-input {{
      flex: 1 1 320px;
      background: var(--bg-subtle);
      color: var(--text-primary);
      border: 1px solid var(--border-card);
      border-radius: 10px;
      padding: 9px 14px;
      font-size: 13px;
      outline: none;
      transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }}
    .timeline-search-input:focus {{
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18);
    }}
    .nl-timeline-shell {{
      position: relative;
      background: linear-gradient(180deg, rgba(2, 132, 199, 0.05) 0%, var(--bg-track) 100%);
      border: 1px solid var(--border-card);
      border-radius: 14px;
      padding: 18px 24px 32px 24px;
      margin-bottom: 16px;
      user-select: none;
    }}
    .nl-timeline-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 14px;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--text-muted);
    }}
    .nl-header-right {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .nl-all-btn {{
      background: var(--bg-card);
      color: var(--text-secondary);
      border: 1px solid var(--border-card);
      border-radius: 999px;
      padding: 4px 12px;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: none;
      cursor: pointer;
      transition: all 0.16s ease;
    }}
    .nl-all-btn:hover {{
      border-color: var(--accent);
      color: var(--accent);
    }}
    .nl-all-btn.active {{
      background: var(--pill-active-bg);
      color: var(--pill-active-text);
      border-color: transparent;
    }}
    .nl-era-bands {{
      position: relative;
      height: 44px;
      margin-bottom: 10px;
    }}
    .nl-era-band {{
      position: absolute;
      top: 0;
      height: 100%;
      padding: 4px 8px;
      border-radius: 8px;
      border: 1px solid var(--border-card);
      background: var(--bg-card);
      color: var(--text-secondary);
      cursor: pointer;
      display: flex;
      flex-direction: column;
      justify-content: center;
      overflow: hidden;
      transition: all 0.18s ease;
      text-align: left;
    }}
    .nl-era-band:hover {{
      border-color: var(--accent);
      color: var(--text-primary);
      background: var(--accent-soft);
    }}
    .nl-era-band.active {{
      background: var(--accent-soft);
      border-color: var(--accent);
      color: var(--accent-text);
      box-shadow: 0 3px 10px rgba(2, 132, 199, 0.14);
    }}
    .nl-era-band-title {{
      font-size: 11px;
      font-weight: 800;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      line-height: 1.25;
    }}
    .nl-era-band-span {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 9.5px;
      font-weight: 600;
      opacity: 0.78;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    @media (max-width: 760px) {{
      .nl-era-bands {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 6px;
        height: auto;
      }}
      .nl-era-band {{
        position: static;
        width: 100% !important;
      }}
    }}
    .nl-active-readout {{
      color: var(--accent);
      font-weight: 800;
      letter-spacing: 0.04em;
    }}
    .nl-axis-wrap {{
      position: relative;
      height: 44px;
      display: flex;
      align-items: center;
    }}
    .nl-axis-line {{
      position: absolute;
      left: 0;
      right: 0;
      top: 50%;
      height: 3px;
      transform: translateY(-50%);
      border-radius: 999px;
      background: linear-gradient(90deg, rgba(14, 165, 233, 0.35) 0%, rgba(56, 189, 248, 0.9) 55%, rgba(59, 130, 246, 0.95) 100%);
      box-shadow: 0 0 12px rgba(56, 189, 248, 0.45);
    }}
    .nl-tick {{
      position: absolute;
      top: 50%;
      transform: translateX(-50%);
      pointer-events: none;
    }}
    .nl-tick-mark {{
      width: 1px;
      height: 12px;
      background: var(--text-muted);
      opacity: 0.45;
      margin: 6px auto 3px auto;
    }}
    .nl-tick-label {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 10.5px;
      font-weight: 700;
      color: var(--text-muted);
      white-space: nowrap;
    }}
    @keyframes blue-dot-pulse {{
      0%, 100% {{ box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.35), 0 0 16px #38BDF8, 0 0 28px rgba(37, 99, 235, 0.85); }}
      50% {{ box-shadow: 0 0 0 7px rgba(56, 189, 248, 0.16), 0 0 22px #7DD3FC, 0 0 36px rgba(56, 189, 248, 1); }}
    }}
    .tl-dot {{
      position: absolute;
      top: 50%;
      width: 11px;
      height: 11px;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 35%, #E0F2FE 0%, #38BDF8 55%, #0284C7 100%);
      border: 1.5px solid rgba(255, 255, 255, 0.9);
      box-shadow: 0 0 8px rgba(56, 189, 248, 0.85), 0 0 16px rgba(2, 132, 199, 0.55);
      transform: translate(-50%, -50%);
      cursor: pointer;
      transition: transform 0.18s ease, box-shadow 0.18s ease;
      z-index: 3;
    }}
    .tl-dot:hover {{
      transform: translate(-50%, -50%) scale(1.65);
      box-shadow: 0 0 14px #7DD3FC, 0 0 24px rgba(56, 189, 248, 0.95);
      z-index: 15;
    }}
    .tl-dot.active {{
      width: 14px;
      height: 14px;
      background: radial-gradient(circle at 35% 35%, #FFFFFF 0%, #7DD3FC 45%, #0284C7 100%);
      border: 2px solid #FFFFFF;
      animation: blue-dot-pulse 2.2s infinite ease-in-out;
      z-index: 12;
    }}
    .tl-dot-tooltip {{
      position: absolute;
      bottom: calc(100% + 10px);
      left: 50%;
      transform: translateX(-50%);
      background: #0F172A;
      color: #F8FAFC;
      border: 1px solid rgba(56, 189, 248, 0.5);
      border-radius: 8px;
      padding: 5px 10px;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.15s ease;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
      z-index: 30;
    }}
    .tl-dot:hover .tl-dot-tooltip {{
      opacity: 1;
    }}

    .carousel-viewport-wrap {{
      position: relative;
      background: var(--bg-track);
      border: 1px solid var(--border-card);
      border-radius: 14px;
      overflow: hidden;
    }}
    .carousel-track {{
      display: flex;
      align-items: stretch;
      gap: 20px;
      overflow-x: auto;
      scroll-snap-type: x mandatory;
      -webkit-overflow-scrolling: touch;
      padding: 20px calc(50% - 175px);
      scrollbar-width: none;
      cursor: grab;
    }}
    .carousel-track:active {{ cursor: grabbing; }}
    .carousel-track::-webkit-scrollbar {{ display: none; }}

    .carousel-card {{
      flex: 0 0 350px;
      scroll-snap-align: center;
      background: var(--bg-card);
      border: 1.5px solid var(--border-card);
      border-radius: 14px;
      padding: 16px 18px;
      display: flex;
      gap: 14px;
      align-items: center;
      cursor: pointer;
      user-select: none;
      transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
      transform: scale(0.92);
      opacity: 0.52;
    }}
    .carousel-card:hover {{ opacity: 0.85; }}
    .carousel-card.active {{
      transform: scale(1.03);
      opacity: 1;
      border-color: var(--accent);
      box-shadow: 0 12px 28px rgba(2, 132, 199, 0.18);
    }}
    .c-thumb {{
      width: 68px;
      height: 68px;
      border-radius: 12px;
      object-fit: cover;
      object-position: top center;
      flex-shrink: 0;
      border: 1px solid var(--border-card);
    }}
    .c-body {{ min-width: 0; flex: 1; }}
    .c-meta-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 4px;
    }}
    .c-year {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 14px;
      font-weight: 800;
      color: var(--accent);
    }}
    .c-focus-pill {{
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 2px 7px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent-text);
      opacity: 0;
    }}
    .carousel-card.active .c-focus-pill {{ opacity: 1; }}
    .c-author {{
      font-size: 15px;
      font-weight: 800;
      color: var(--text-primary);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      margin-bottom: 3px;
    }}
    .c-work {{
      font-size: 12px;
      color: var(--text-muted);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
      line-height: 1.35;
    }}
    .nav-paddle {{
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 36px;
      height: 36px;
      border-radius: 999px;
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      color: var(--text-primary);
      font-size: 18px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 5;
      box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    }}
    .nav-paddle:hover {{ background: var(--accent); color: #FFFFFF; }}
    .nav-paddle.left {{ left: 10px; }}
    .nav-paddle.right {{ right: 10px; }}

    /* TWO-COLUMN GRID */
    .two-col-grid {{
      display: grid;
      grid-template-columns: 1fr 1.15fr;
      gap: 26px;
      align-items: start;
    }}
    .two-col-equal, .grid-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
    }}
    .grid-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }}
    @media (max-width: 900px) {{
      .two-col-grid, .two-col-equal, .grid-2, .grid-3 {{ grid-template-columns: 1fr; }}
    }}

    /* CARDS & BOXES */
    .paper-prose-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 16px;
      padding: 22px 26px;
      box-shadow: var(--shadow-card);
      margin-bottom: 14px;
    }}
    .paper-prose-card h3 {{
      font-size: 20px;
      font-weight: 800;
      color: var(--text-primary);
      margin: 6px 0 12px 0;
      letter-spacing: -0.015em;
    }}
    .paper-prose-card p {{
      font-size: 14.5px;
      line-height: 1.75;
      color: var(--text-secondary);
      margin-bottom: 10px;
    }}
    .paper-prose-card p:last-child {{ margin-bottom: 0; }}
    .paper-prose-card b {{ color: var(--text-primary); }}

    .math-display {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 12px;
      padding: 16px 20px;
      margin: 12px 0;
      overflow-x: auto;
      text-align: center;
      box-shadow: var(--shadow-card);
    }}

    .paper-quote {{
      background: var(--quote-bg);
      border-left: 3px solid var(--quote-border);
      border-radius: 0 10px 10px 0;
      padding: 14px 18px;
      margin: 14px 0;
      font-style: italic;
      font-size: 14.5px;
      line-height: 1.7;
      color: var(--text-primary);
    }}
    .paper-note {{
      background: var(--note-bg);
      border-left: 3px solid var(--note-border);
      border-radius: 0 10px 10px 0;
      padding: 14px 18px;
      margin: 14px 0;
      font-size: 14px;
      line-height: 1.7;
      color: var(--note-text);
    }}
    .paper-figure-header {{
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      color: var(--text-primary);
      background: var(--bg-subtle);
      border: 1px solid var(--border-card);
      border-bottom: none;
      border-radius: 12px 12px 0 0;
      padding: 11px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .paper-figure-body {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      padding: 10px;
    }}
    .paper-figure-caption {{
      font-size: 13px;
      line-height: 1.65;
      color: var(--text-muted);
      background: var(--bg-subtle);
      border: 1px solid var(--border-card);
      border-top: none;
      border-radius: 0 0 12px 12px;
      padding: 12px 16px;
      margin-bottom: 16px;
    }}
    .paper-figure-caption b {{ color: var(--text-primary); }}

    .metrics-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin: 12px 0;
    }}
    .metric-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 12px;
      padding: 14px 16px;
      box-shadow: var(--shadow-card);
    }}
    .metric-lbl {{
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-muted);
      margin-bottom: 4px;
    }}
    .metric-val {{
      font-size: 22px;
      font-weight: 800;
      color: var(--text-primary);
    }}
    .metric-delta {{
      font-size: 11.5px;
      font-weight: 600;
      color: var(--accent);
      margin-top: 2px;
    }}

    /* LAB PORTAL CARDS */
    .lab-portal-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 16px;
      padding: 24px 26px;
      box-shadow: var(--shadow-card);
      transition: transform 0.22s ease, border-color 0.22s ease;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .lab-portal-card:hover {{
      transform: translateY(-3px);
      border-color: var(--accent);
    }}
    .lab-portal-icon {{ font-size: 32px; margin-bottom: 10px; display: inline-block; }}
    .lab-portal-title {{ font-size: 18px; font-weight: 800; color: var(--text-primary); margin-bottom: 8px; }}
    .lab-portal-tags {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }}
    .lab-portal-tag {{
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      padding: 3px 8px;
      border-radius: 6px;
      background: var(--bg-track);
      color: var(--accent-text);
      border: 1px solid var(--border-card);
    }}
    .lab-portal-desc {{
      font-size: 13.5px;
      line-height: 1.65;
      color: var(--text-secondary);
      margin-bottom: 16px;
    }}

    /* BUTTONS */
    .btn-primary {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 100%;
      background: var(--btn-primary-bg);
      color: var(--btn-primary-text);
      border: 1px solid var(--btn-primary-bg);
      border-radius: 10px;
      padding: 10px 18px;
      font-size: 13.5px;
      font-weight: 700;
      cursor: pointer;
      text-decoration: none;
      transition: opacity 0.18s ease, transform 0.18s ease;
    }}
    .btn-primary:hover {{ opacity: 0.92; transform: translateY(-1px); }}
    .btn-secondary {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: var(--btn-sec-bg);
      color: var(--btn-sec-text);
      border: 1px solid var(--btn-sec-border);
      border-radius: 10px;
      padding: 8px 16px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      margin-bottom: 14px;
    }}
    .btn-secondary:hover {{ border-color: var(--accent); color: var(--text-primary); }}

    /* FORCING BAR */
    .forcing-bar {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-radius: 14px;
      padding: 14px 20px;
      margin-bottom: 16px;
      box-shadow: var(--shadow-card);
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 14px;
      align-items: center;
    }}
    @media (max-width: 900px) {{
      .forcing-bar {{ grid-template-columns: 1fr 1fr; }}
    }}
    .forcing-item label {{
      display: block;
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      margin-bottom: 4px;
    }}
    .forcing-item input[type=range], .forcing-item select {{
      width: 100%;
      accent-color: var(--accent);
    }}
    .forcing-item select {{
      background: var(--bg-subtle);
      color: var(--text-primary);
      border: 1px solid var(--border-card);
      padding: 6px 8px;
      border-radius: 8px;
      font-size: 12.5px;
    }}

    .view-section {{ display: none; }}
    .view-section.active {{ display: block; }}
    .sub-view {{ display: none; }}
    .sub-view.active {{ display: block; }}

    .split-section-divider {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin: 8px 0 18px 0;
    }}
    .split-line {{ flex: 1; height: 1px; background: var(--border-card); }}
    .split-label {{
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--text-muted);
    }}
    iframe.sim-frame {{
      width: 100%;
      border: none;
      border-radius: 12px;
      background: transparent;
    }}

    /* SECCIONES NUMERADAS DE LA LANDING & BLOQUES DOCUMENTALES */
    .editorial-section-banner {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      padding: 14px 20px;
      margin: 26px 0 16px 0;
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-left: 4px solid var(--accent);
      border-radius: 12px;
      box-shadow: var(--shadow-card);
    }}
    .editorial-sec-num {{
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--accent);
    }}
    .editorial-sec-title {{
      font-size: 17px;
      font-weight: 800;
      color: var(--text-primary);
      letter-spacing: -0.01em;
    }}
    .editorial-sec-sub {{
      font-size: 12.5px;
      color: var(--text-muted);
    }}
    .era-overview-box {{
      background: var(--bg-subtle);
      border: 1px solid var(--border-card);
      border-radius: 12px;
      padding: 14px 18px;
      margin-bottom: 14px;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }}
    .meta-grid-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      padding: 12px 16px;
      background: var(--bg-subtle);
      border-top: 1px solid var(--border-card);
      font-size: 12px;
    }}
    .meta-item-lbl {{
      font-size: 10px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--accent);
      margin-bottom: 3px;
    }}
    .meta-item-val {{
      color: var(--text-secondary);
      line-height: 1.45;
      font-weight: 500;
    }}
    .crisis-box {{
      background: rgba(225, 29, 72, 0.06);
      border-left: 3px solid #E11D48;
      border-radius: 0 10px 10px 0;
      padding: 12px 16px;
      margin: 12px 0 14px 0;
      font-size: 13.5px;
      line-height: 1.65;
      color: var(--text-secondary);
    }}
    .crisis-title {{
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #E11D48;
      margin-bottom: 4px;
    }}
    .experiment-box {{
      background: var(--bg-card);
      border: 1px solid var(--border-card);
      border-top: 3px solid #10B981;
      border-radius: 14px;
      padding: 18px 22px;
      box-shadow: var(--shadow-card);
      margin-top: 14px;
    }}
    .experiment-title {{
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      color: #10B981;
      margin-bottom: 6px;
    }}
    .eq-terms-list {{
      list-style: none;
      padding: 10px 14px;
      margin: 10px 0;
      background: var(--bg-subtle);
      border: 1px solid var(--border-card);
      border-radius: 10px;
      font-size: 12.5px;
      line-height: 1.6;
      color: var(--text-secondary);
    }}
    .eq-terms-list li {{
      padding: 4px 0;
      border-bottom: 1px dashed var(--border-card);
    }}
    .eq-terms-list li:last-child {{
      border-bottom: none;
    }}
    .lab-bridge-card {{
      background: var(--bg-card);
      border: 1.5px solid var(--accent);
      border-radius: 14px;
      padding: 16px 20px;
      margin-top: 14px;
      box-shadow: var(--shadow-card);
    }}
    .c-era-tag {{
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--text-muted);
      margin-bottom: 2px;
      display: block;
    }}
  </style>
</head>
<body>
  <canvas id="starry-fluid-canvas"></canvas>
  <div class="container">
    <!-- CABECERA SUPERIOR + MENÚ A+B (CARRUSEL + MEGA-MENÚ DESPLEGABLE) + TEMA -->
    <header class="top-header">
      <div class="brand" onclick="switchDivision('timeline')" title="Volver al Inicio (Cronología)" style="display:flex; align-items:center; gap:10px; cursor:pointer;">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="32" height="32" fill="none" aria-label="Science Lab Logo" style="flex-shrink:0;">
          <ellipse cx="32" cy="32" rx="26" ry="12" transform="rotate(-28 32 32)" stroke="var(--accent)" stroke-width="2.8" stroke-linecap="round"/>
          <ellipse cx="32" cy="32" rx="26" ry="12" transform="rotate(28 32 32)" stroke="var(--accent)" stroke-width="1.6" stroke-opacity="0.4" stroke-dasharray="3 3"/>
          <path d="M10 40 C19 40, 23 17, 32 17 C41 17, 45 40, 54 40" stroke="var(--text-primary)" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="32" cy="17" r="3.4" fill="var(--accent)"/>
          <circle cx="51" cy="22" r="2.6" fill="var(--accent)"/>
        </svg>
        <div>
          <span class="brand-logo">SCIENCE LAB</span>
          <span class="brand-sub">· FÍSICA TEÓRICA, ESTADÍSTICA & MÉTODOS</span>
        </div>
      </div>
      <div class="top-right-cluster">
        <div class="nav-hybrid-wrap" id="nav-hybrid-wrap">
          <div class="nav-hybrid-pill">
            <button class="nav-carousel-arrow" onclick="cycleDivision(-1)" title="Sección anterior">‹</button>
            <button class="nav-dropdown-trigger" id="nav-dropdown-trigger" onclick="toggleNavDropdown(event)">
              <span id="nav-current-label">☰ Divisiones del Lab</span>
              <span class="nav-chev">▾</span>
            </button>
            <button class="nav-carousel-arrow" onclick="cycleDivision(1)" title="Siguiente sección">›</button>
          </div>
          <div class="nav-dropdown-menu" id="nav-dropdown-menu">
            <div class="nav-dropdown-head">
              <span>Divisiones de Investigación</span>
              <span>Clic para abrir · ‹ › para rotar</span>
            </div>
            <div class="nav-dropdown-grid">
              <button class="nav-drop-item" data-div="optica" onclick="switchDivision('optica')">
                <span class="nav-drop-icon">🌿</span>
                <div>
                  <div class="nav-drop-title">Ecología y Luz</div>
                  <div class="nav-drop-sub">Gemelo SPAC, PROSPECT-SAIL, SIF y Weibull</div>
                </div>
              </button>
              <button class="nav-drop-item" data-div="bioacustica" onclick="switchDivision('bioacustica')">
                <span class="nav-drop-icon">🔊</span>
                <div>
                  <div class="nav-drop-title">Bioacústica</div>
                  <div class="nav-drop-sub">Cavitación xilemática UAE, Wavelets y fonones</div>
                </div>
              </button>
              <button class="nav-drop-item" data-div="informacional" onclick="switchDivision('informacional')">
                <span class="nav-drop-icon">🌐</span>
                <div>
                  <div class="nav-drop-title">Campos Informacionales</div>
                  <div class="nav-drop-sub">Prigogine σ, Transfer Entropy y Energía Libre</div>
                </div>
              </button>
              <button class="nav-drop-item" data-div="fundamental" onclick="switchDivision('fundamental')">
                <span class="nav-drop-icon">⚛️</span>
                <div>
                  <div class="nav-drop-title">Física Fundamental</div>
                  <div class="nav-drop-sub">Wheeler, Planck GUP, Dirac y propagador Feynman</div>
                </div>
              </button>
              <button class="nav-drop-item" data-div="latente" onclick="switchDivision('latente')">
                <span class="nav-drop-icon">🧠</span>
                <div>
                  <div class="nav-drop-title">Dinámica Latente</div>
                  <div class="nav-drop-sub">Langevin SDE, Madelung y métricas en Transformers</div>
                </div>
              </button>
              <button class="nav-drop-item" data-div="estadistica" onclick="switchDivision('estadistica')">
                <span class="nav-drop-icon">📊</span>
                <div>
                  <div class="nav-drop-title">Estadística & Métodos</div>
                  <div class="nav-drop-sub">Atlas de R, teoría de errores, muestreo y variedades</div>
                </div>
              </button>
            </div>
          </div>
        </div>
        <div class="segmented-group" id="theme-switcher">
          <button class="seg-btn active" data-theme-val="light" onclick="setTheme('light')">☀️ Versión Clara (Paper)</button>
          <button class="seg-btn" data-theme-val="dark" onclick="setTheme('dark')">🌙 Modo Oscuro (Monolith)</button>
        </div>
        <button id="starry-square-btn" class="starry-square-btn" onclick="toggleStarryTheme()" title="Activar / Desactivar Fondo Surrealista (La Noche Estrellada)" aria-label="Fondo Surrealista"></button>
      </div>
    </header>

    <!-- =====================================================================
         VISTA 0: LANDING · CRONOLOGÍA HISTÓRICA EN 2 SECCIONES + 5 ERAS
         ===================================================================== -->
    <section id="view-timeline" class="view-section active">
      <!-- HERO CABECERA DEL PORTAL (FULL-BLEED) -->
      <div class="lab-hero">
        <div class="lab-hero-inner">
          <div class="lab-hero-copy">
            <div class="lab-hero-badge">OPEN RESEARCH WORKBENCH · 6 DIVISIONES</div>
            <h1 class="lab-hero-title">SCIENCE LAB</h1>
            <div class="lab-hero-subtitle">Física Teórica · Dinámica Latente · Estadística Visual</div>
            <p class="lab-hero-desc">
              Un entorno vivo para explorar 67 hitos fundacionales de la física, simular sistemas complejos en tiempo real y dominar figuras en R, teoría del error, muestreo y variedades multidimensionales.
            </p>
            <div class="lab-hero-actions">
              <a href="#sec-carousel" class="lab-hero-cta primary">Explorar Cronología (67 Hitos)</a>
              <button class="lab-hero-cta secondary" onclick="switchDivision('estadistica')">Ir a Estadística &amp; Métodos</button>
            </div>
          </div>
        </div>
      </div>

      <!-- PANEL DE MÉTRICAS Y 6 DIVISIONES DEBAJO DEL HERO -->
      <div class="lab-hero-panel">
        <div class="lab-hero-stats">
          <div>
            <div class="lab-hero-stat-num">67</div>
            <div class="lab-hero-stat-lbl">Hitos Históricos</div>
          </div>
          <div>
            <div class="lab-hero-stat-num">6</div>
            <div class="lab-hero-stat-lbl">Divisiones Lab</div>
          </div>
          <div>
            <div class="lab-hero-stat-num">100%</div>
            <div class="lab-hero-stat-lbl">Interactivo</div>
          </div>
        </div>
        <div class="lab-hero-pills">
          <button class="lab-hero-pill" onclick="switchDivision('optica')">🌿 Ecología y Luz</button>
          <button class="lab-hero-pill" onclick="switchDivision('bioacustica')">🔊 Bioacústica</button>
          <button class="lab-hero-pill" onclick="switchDivision('informacional')">🌐 Informacional</button>
          <button class="lab-hero-pill" onclick="switchDivision('fundamental')">⚛️ Fundamental</button>
          <button class="lab-hero-pill" onclick="switchDivision('latente')">🧠 Dinámica Latente</button>
          <button class="lab-hero-pill" onclick="switchDivision('estadistica')">📊 Estadística &amp; R</button>
        </div>
      </div>

      <div class="paper-masthead">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:6px;">
          <div class="paper-pretitle" style="margin:0;">ARCHIVO HISTÓRICO INTERACTIVO · HISTORIA & FILOSOFÍA DE LA FÍSICA (250 a.C. – 2019)</div>
          <div style="display:flex; gap:6px; flex-wrap:wrap;">
            <a href="#sec-carousel" class="seg-btn" style="font-size:11.5px; padding:4px 10px; text-decoration:none; background:var(--bg-track); border:1px solid var(--border-card);">I · Eras & Carrusel (67 Hitos)</a>
            <a href="#sec-dossier" class="seg-btn" style="font-size:11.5px; padding:4px 10px; text-decoration:none; background:var(--bg-track); border:1px solid var(--border-card);">II · Expediente Documental</a>
          </div>
        </div>
        <h1 class="paper-headline">Los Grandes Momentos de la Física: De Arquímedes, Galileo y Newton a la Espuma Cuántica, el Bosón de Higgs y M87*</h1>
        <div class="paper-byline">
          <b>Curaduría Histórica:</b> 67 Hitos Fundacionales · 5 Eras Paradigmáticas (250 a.C. – 2019) · Cambridge Digital Library · Princeton Einstein Papers · Royal Society · CERN · LIGO · EHT · Nobel Foundation &nbsp;|&nbsp;
          <b>Archivo:</b> Fuentes Primarias Abiertas
        </div>
        <div class="paper-abstract">
          <b>Arquitectura de la Cronología:</b> El archivo está estructurado en <b>dos secciones editoriales</b>: <b>(I)</b> Explorador por <b>5 Grandes Eras Paradigmáticas</b>, buscador instantáneo y carrusel horizontal deslizable con el trackpad (<b>67 revoluciones científicas</b> desde Arquímedes en el 250 a.C. hasta la primera imagen del horizonte de sucesos M87* en 2019); y <b>(II)</b> <b>Expediente Documental Expandido en Dos Columnas</b> con la crisis previa, el experimento crucial, doble formulación matemática con diccionario físico de términos y puente directo al laboratorio.
        </div>
      </div>

      <!-- SECCIÓN I: ERAS PARADIGMÁTICAS & CARRUSEL HORIZONTAL CON TRACKPAD -->
      <div class="editorial-section-banner" id="sec-carousel">
        <div>
          <div class="editorial-sec-num">SECCIÓN I · PANORAMA EVOLUTIVO POR ÉPOCAS (67 HITOS FUNDAMENTALES)</div>
          <div class="editorial-sec-title">Las Cinco Grandes Eras Paradigmáticas, Buscador & Carrusel Horizontal</div>
        </div>
        <div class="editorial-sec-sub">Filtra por época histórica, busca por autor/concepto o desliza con dos dedos en el trackpad</div>
      </div>

      <div class="carousel-shell" id="carousel-shell">
        <!-- Fila 1: Buscador Amplio + Contador + Pista de Trackpad -->
        <div class="timeline-controls-top">
          <input type="search" id="milestone-search-input" class="timeline-search-input" placeholder="🔍 Buscar entre los 67 hitos (autor, año, ecuación, concepto)..." oninput="onSearchMilestones(this.value)">
          <div style="display:flex; align-items:center; gap:10px;">
            <span class="carousel-counter" id="slide-counter">01 / 67</span>
            <div class="pad-hint">⟷ Desliza con dos dedos en el pad</div>
          </div>
        </div>

        <!-- Línea del Tiempo No Lineal (250 a.C. -> Contemporaneidad) con Bandas de Era Integradas + Puntos Azules -->
        <div class="nl-timeline-shell">
          <div class="nl-timeline-header">
            <span>Línea Temporal No Lineal · 250 a.C. → Contemporaneidad (clic en banda de era o punto azul)</span>
            <div class="nl-header-right">
              <span class="nl-active-readout" id="nl-active-readout">250 a.C. · Arquímedes</span>
              <button id="era-all-btn" class="nl-all-btn active" onclick="selectEra('all')">Todas (67)</button>
            </div>
          </div>
          <div class="nl-era-bands" id="era-filter-bar"></div>
          <div class="nl-axis-wrap" id="nl-axis-wrap">
            <div class="nl-axis-line"></div>
            <div id="nl-ticks-layer"></div>
            <div id="year-nodes"></div>
          </div>
        </div>

        <!-- Resumen de la Era Activa -->
        <div class="era-overview-box" id="era-overview-box">
          <div style="flex:1; min-width:260px;">
            <div class="paper-pretitle" id="era-box-span" style="margin-bottom:3px;">250 A.C. – 2019 · 67 HITOS FUNDAMENTALES</div>
            <div style="font-size:15.5px; font-weight:800; color:var(--text-primary); margin-bottom:4px;" id="era-box-title">Panorama Completo · De Arquímedes al Horizonte de Sucesos M87*</div>
            <div style="font-size:13px; color:var(--text-secondary); line-height:1.55;" id="era-box-desc"></div>
          </div>
        </div>

        <!-- Pista deslizable con Trackpad -->
        <div class="carousel-viewport-wrap">
          <button class="nav-paddle left" onclick="scrollToSlide(activeIndex - 1)" title="Hito anterior">‹</button>
          <div class="carousel-track" id="carousel-track"></div>
          <button class="nav-paddle right" onclick="scrollToSlide(activeIndex + 1)" title="Siguiente hito">›</button>
        </div>
      </div>

      <!-- SECCIÓN II: EXPEDIENTE DOCUMENTAL Y MATEMÁTICO EN DOS COLUMNAS -->
      <div class="editorial-section-banner" id="sec-dossier">
        <div>
          <div class="editorial-sec-num">SECCIÓN II · ESTUDIO MONOGRÁFICO EN DOS COLUMNAS</div>
          <div class="editorial-sec-title" id="split-label">Expediente Documental: 1638 · Galileo Galilei</div>
        </div>
        <div class="editorial-sec-sub" id="split-era-badge">ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN</div>
      </div>

      <!-- ESTRUCTURA EN DOS COLUMNAS EXPANDIDA -->
      <div class="two-col-grid" id="two-column-study">
        <!-- Columna Izquierda: Retrato, Ficha Institucional, Manuscrito, Cita y Experimento Crucial -->
        <div>
          <div class="paper-prose-card" style="padding:0; overflow:hidden;">
            <img id="detail-img" src="" alt="" style="width:100%; height:360px; object-fit:cover; object-position:top center; display:block; border-bottom:1px solid var(--border-card);">
            <div id="detail-caption" style="padding:12px 16px; font-size:12.5px; color:var(--text-muted); font-style:italic;"></div>
            <div class="meta-grid-2">
              <div>
                <div class="meta-item-lbl">🏛️ Institución & Laboratorio</div>
                <div class="meta-item-val" id="detail-institution"></div>
              </div>
              <div>
                <div class="meta-item-lbl">🤝 Interlocutores & Referentes</div>
                <div class="meta-item-val" id="detail-collaborators"></div>
              </div>
            </div>
          </div>

          <div style="margin: 12px 0;">
            <a id="detail-link" href="#" target="_blank" class="btn-primary"></a>
          </div>

          <blockquote id="detail-quote" class="paper-quote"></blockquote>

          <!-- Bloque Nuevo: El Experimento o Gedankenexperiment Crucial -->
          <div class="experiment-box">
            <div class="experiment-title">🔬 EXPERIMENTO CRUCIAL & VERIFICACIÓN EMPÍRICA</div>
            <p id="detail-experiment" style="font-size:13.8px; line-height:1.7; color:var(--text-secondary); margin:0;"></p>
          </div>
        </div>

        <!-- Columna Derecha: Crisis Previa, Ruptura Conceptual, Ecuaciones Dobles + Desglose y Puente al Laboratorio -->
        <div>
          <div class="paper-prose-card">
            <div id="detail-pretitle" class="paper-pretitle"></div>
            <h3 id="detail-headline" style="margin-bottom:4px;"></h3>
            <div id="detail-work" style="font-size:14.5px; font-weight:700; color:var(--accent); margin-bottom:12px;"></div>

            <!-- Crisis o Paradoja Previa -->
            <div class="crisis-box">
              <div class="crisis-title">⚡ LA CRISIS O PARADOJA PREVIA</div>
              <div id="detail-crisis"></div>
            </div>

            <!-- Ruptura Conceptual -->
            <div style="font-size:11px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; color:var(--accent); margin-bottom:4px;">💡 LA RUPTURA CONCEPTUAL & NUEVO FORMALISMO</div>
            <p id="detail-summary"></p>
          </div>

          <!-- Formulación Matemática Nuclear + Ecuación Secundaria + Diccionario de Términos -->
          <div class="paper-prose-card">
            <div class="paper-pretitle">📐 FORMULACIÓN MATEMÁTICA NUCLEAR & LEYES DERIVADAS</div>
            <div id="detail-math" class="math-display"></div>
            <div id="detail-math-sec" class="math-display" style="margin-top:8px;"></div>

            <div style="font-size:11px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; color:var(--text-muted); margin-top:12px; margin-bottom:4px;">DICCIONARIO FÍSICO DE OPERADORES Y VARIABLES</div>
            <ul class="eq-terms-list" id="detail-eq-terms"></ul>

            <p id="detail-eq-notes" style="font-size:13px; color:var(--text-muted); margin-top:8px; line-height:1.6;"></p>
          </div>

          <!-- Legado Histórico + Puente Directo con el Laboratorio -->
          <div class="paper-note">
            <b>Legado Histórico & Trascendencia:</b> <span id="detail-legacy"></span>
          </div>

          <div class="lab-bridge-card">
            <div class="paper-pretitle" style="margin-bottom:4px;">🔗 CONEXIÓN DIRECTA CON EL LABORATORIO EXPERIMENTAL</div>
            <p id="detail-lab-reason" style="font-size:13.5px; line-height:1.6; color:var(--text-secondary); margin-bottom:12px;"></p>
            <button id="detail-lab-btn" class="btn-primary" onclick=""></button>
          </div>
        </div>
      </div>
    </section>

    <!-- =====================================================================
         VISTA 1: ECOLOGÍA Y LUZ (GEMELO DIGITAL BIOFÍSICO)
         ===================================================================== -->
    <section id="view-optica" class="view-section">
      <button class="btn-secondary" onclick="switchDivision('timeline')">🏛️ ← Volver a Cronología (Landing)</button>

      <div class="forcing-bar">
        <div class="forcing-item">
          <label>Especie Vegetal</label>
          <select id="opt-especie" onchange="updateOptica()">
            <option value="avellano">Avellano europeo</option>
            <option value="vid">Vid Cabernet</option>
            <option value="cerezo">Cerezo Bing</option>
          </select>
        </div>
        <div class="forcing-item">
          <label>Ψ_50 Letal: <span id="lbl-psi50">-2.8</span> MPa</label>
          <input type="range" id="opt-psi50" min="-5.0" max="-1.0" step="0.1" value="-2.8" oninput="updateOptica()">
        </div>
        <div class="forcing-item">
          <label>VPD Aire: <span id="lbl-vpd">3.6</span> kPa</label>
          <input type="range" id="opt-vpd" min="0.5" max="6.0" step="0.1" value="3.6" oninput="updateOptica()">
        </div>
        <div class="forcing-item">
          <label>Radiación Rg: <span id="lbl-rg">920</span> W/m²</label>
          <input type="range" id="opt-rg" min="100" max="1100" step="20" value="920" oninput="updateOptica()">
        </div>
        <div class="forcing-item">
          <label>Ψ Suelo: <span id="lbl-psisoil">-0.42</span> MPa</label>
          <input type="range" id="opt-psisoil" min="-2.5" max="-0.02" step="0.02" value="-0.42" oninput="updateOptica()">
        </div>
      </div>

      <div class="paper-masthead">
        <div class="paper-pretitle">MONOGRAFÍA CIENTÍFICA INTERACTIVA · BIOFÍSICA VEGETAL & TRANSFERENCIA RADIATIVA</div>
        <h1 class="paper-headline">Gemelo Digital Biofísico: Acoplamiento Cuántico-Hidráulico del Continuo Suelo-Planta-Atmósfera</h1>
        <div class="paper-byline">
          <b>Marco Teórico:</b> Jacquemoud & Baret (PROSPECT) · Verhoef (SAIL) · Norman & Kustas (TSEB) · Tyree & Sperry (Xylem Cavitation) &nbsp;|&nbsp;
          <b>Afiliación:</b> Wageningen · NASA-JPL · Caltech
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> Formulación unificada del gemelo digital agroecológico a partir de principios físicos primeros. Se resuelve simultáneamente la transferencia radiativa foliar (PROSPECT-SAIL), la competencia de desexcitación cuántica de excitones en el Fotosistema II (Fluorescencia Solar Inducida SIF), el balance energético de dos fuentes (TSEB) y la pérdida de conductividad hidráulica en el xilema bajo tensión negativa metaestable.
        </div>
      </div>

      <div style="margin-bottom: 16px;">
        <div class="segmented-group" id="optica-nav">
          <button class="seg-btn active" onclick="switchSub('optica', 0, this)">Síntesis · Gemelo Digital Unificado</button>
          <button class="seg-btn" onclick="switchSub('optica', 1, this)">Área 1 · Óptica Cuántica (PROSPECT-SAIL)</button>
          <button class="seg-btn" onclick="switchSub('optica', 2, this)">Área 2 · Fotoquímica & SIF</button>
          <button class="seg-btn" onclick="switchSub('optica', 3, this)">Área 3 · Termodinámica TSEB</button>
          <button class="seg-btn" onclick="switchSub('optica', 4, this)">Área 4 · Hidráulica & Cavitación</button>
        </div>
      </div>

      <!-- Sub 0: Síntesis -->
      <div id="optica-sub-0" class="sub-view active">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SÍNTESIS EJECUTIVA · CONTINUO SUELO-PLANTA-ATMÓSFERA (SPAC)</div>
              <h3>Gobierno Hidráulico y Termodinámico del Dosel</h3>
              <p>El transporte de agua desde la rizósfera hasta la atmósfera obedece a la caída de potencial químico a través de resistencias hidráulicas acopladas en serie. La planta regula su conductancia estomática \\(g_s\\) para maximizar la asimilación de carbono evitando cruzar el umbral de fractura capilar \\(\\Psi_{{50}}\\).</p>
            </div>
            <div class="math-display">$$J_w = -K_{{\\text{{xilema}}}}(\\Psi) \\frac{{\\partial \\Psi}}{{\\partial z}} = \\frac{{\\Psi_{{\\text{{suelo}}}} - \\Psi_{{\\text{{tallo}}}}}}{{R_{{\\text{{raíz}}}} + R_{{\\text{{xilema}}}}}}, \\qquad \\Phi_{{\\text{{PSII}}}} + \\Phi_{{\\text{{NPQ}}}} + \\Phi_{{\\text{{SIF}}}} = 1$$</div>
            <div class="metrics-grid">
              <div class="metric-card"><div class="metric-lbl">Potencial Xilema (Ψ_stem)</div><div class="metric-val" id="m-psistem">-1.48 MPa</div><div class="metric-delta" id="m-hsm">HSM: +1.32 MPa</div></div>
              <div class="metric-card"><div class="metric-lbl">Pérdida Conductividad (PLC)</div><div class="metric-val" id="m-plc">1.4 %</div><div class="metric-delta">Weibull Sigmoide</div></div>
              <div class="metric-card"><div class="metric-lbl">Conductancia Pura (g_s)</div><div class="metric-val" id="m-gs">0.320 mol/m²s</div><div class="metric-delta" id="m-tc">T_canopia: 30.8 °C</div></div>
              <div class="metric-card"><div class="metric-lbl">Rendimiento Cuántico Φ_PSII</div><div class="metric-val" id="m-phipsii">0.680</div><div class="metric-delta" id="m-phisif">Φ_SIF: 0.032</div></div>
            </div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.1 · PERFIL DE POTENCIAL HÍDRICO SPAC & CURVA WEIBULL</span><span>ACOPLAMIENTO EN TIEMPO REAL</span></div>
            <div class="paper-figure-body"><div id="plot-opt-spac" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Diagnóstico del Gemelo Digital:</b> Caída de potencial hídrico desde el suelo hasta la hoja y posición operativa instantánea sobre la curva de vulnerabilidad a la cavitación.</div>
          </div>
        </div>
      </div>

      <!-- Sub 1: PROSPECT-SAIL -->
      <div id="optica-sub-1" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 1.1 · TRANSFERENCIA RADIATIVA FOLIAR</div>
              <h3>Inversión Espectral PROSPECT-D + 4SAIL</h3>
              <p>La hoja se modela como una pila de \\(N\\) placas dieléctricas separadas por espacios de aire intercelulares. Los coeficientes de absorción específica de clorofila \\(C_{{ab}}\\), agua equivalente \\(EWT\\) y materia seca \\(LMA\\) determinan la reflectancia hemisférica direccional \\(R(\\lambda)\\).</p>
            </div>
            <div class="math-display">$$k(\\lambda) = \\frac{{C_{{ab}} k_{{ab}}(\\lambda) + C_w k_w(\\lambda) + C_m k_m(\\lambda)}}{{N}}, \\qquad R(\\lambda) = f\\big(N, C_{{ab}}, EWT, LMA, LAI\\big)$$</div>
            <div class="paper-note"><b>Detección Precoz en SWIR (1450 y 1940 nm):</b> Las bandas de absorción vibracional del enlace O–H en el infrarrojo de onda corta detectan la caída de contenido hídrico foliar antes de que se degrade la clorofila en el espectro visible.</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.2 · ESPECTRO CONTINUO DE REFLECTANCIA R(λ)</span><span>PROSPECT-SAIL (400 - 2400 NM)</span></div>
            <div class="paper-figure-body"><div id="plot-opt-rtm" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Firma multiespectral:</b> El borde rojo (<i>Red-Edge</i> a 715 nm) y los valles hídricos SWIR responden dinámicamente al potencial del suelo y la turgencia foliar.</div>
          </div>
        </div>
      </div>

      <!-- Sub 2: Fotoquímica & SIF -->
      <div id="optica-sub-2" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 1.2 · FOTOQUÍMICA CUÁNTICA & SIF</div>
              <h3>Ley de Conservación de Excitones en el Fotosistema II</h3>
              <p>Todo fotón absorbido por la antena de clorofila sigue tres vías cuánticas competitivas: transporte electrónico fotoquímico (\\(\\Phi_{{\\text{{PSII}}}}\\)), disipación térmica regulada por el ciclo de las xantofilas (\\(\\Phi_{{\\text{{NPQ}}}}\\)) o reemisión radiativa como Fluorescencia Solar Inducida (\\(\\Phi_{{\\text{{SIF}}}}\\)).</p>
            </div>
            <div class="math-display">$$\\Phi_{{\\text{{PSII}}}} + \\Phi_{{\\text{{NPQ}}}} + \\Phi_{{\\text{{SIF}}}} = 1, \\qquad \\text{{SIF}}(\\lambda) = \\text{{PAR}} \\cdot f_{{\\text{{APAR}}}} \\cdot \\Phi_{{\\text{{SIF}}}}(\\lambda) \\cdot f_{{\\text{{esc}}}}(\\lambda)$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.3 · ESPECTRO DE EMISIÓN DE FLUORESCENCIA SIF</span><span>LÍNEAS FRAUNHOFER O2-B (687 NM) Y O2-A (760 NM)</span></div>
            <div class="paper-figure-body"><div id="plot-opt-sif" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Diagnóstico cuántico temprano:</b> Los dobletes de emisión a 685 nm y 740 nm revelan el bloqueo del aceptor \\(Q_A\\) por cierre estomático 48–72 h antes del amarilleamiento foliar.</div>
          </div>
        </div>
      </div>

      <!-- Sub 3: TSEB -->
      <div id="optica-sub-3" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 1.3 · BALANCE ENERGÉTICO DE DOS FUENTES (TSEB)</div>
              <h3>Desacople Térmico Suelo-Dosel y Conductancia Pura</h3>
              <p>El modelo Two-Source Energy Balance (Norman & Kustas) separa la radiancia térmica del suelo desnudo caliente de la temperatura real de la canopia \\(T_c\\), invirtiendo la conductancia estomática \\(g_s\\) sin recurrir a factores empíricos \\(K_c\\).</p>
            </div>
            <div class="math-display">$$R_{{n,c}} = H_c + \\lambda \\mathcal{{T}}_r, \\qquad R_{{n,s}} = H_s + G + \\lambda E_s$$</div>
            <div class="math-display">$$g_s = \\frac{{1}}{{(R_{{\\text{{canopy}}}} / \\text{{LAI}})}} \\times \\left( \\frac{{P_{{\\text{{atm}}}}}}{{R_{{\\text{{gas}}}} T_c}} \\right)$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.4 · PARTICIÓN DE FLUJOS ENERGÉTICOS TSEB</span><span>BALANCE RADIATIVO SUELO-DOSEL (W/M²)</span></div>
            <div class="paper-figure-body"><div id="plot-opt-tseb" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Desacople radiativo:</b> La canopia sana convierte la radiación neta en calor latente transpiratorio (\\(\\lambda \\mathcal{{T}}_r\\)), mientras que el suelo seco la disipa como calor sensible (\\(H_s\\)).</div>
          </div>
        </div>
      </div>

      <!-- Sub 4: Hidráulica & Cavitación -->
      <div id="optica-sub-4" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 1.4 · DINÁMICA DE FRACTURA EN AGUA METAESTABLE</div>
              <h3>Cavitación por Air-Seeding y Margen de Seguridad (HSM)</h3>
              <p>La savia xilemática asciende bajo presiones absolutas negativas (\\(\\Psi < 0\\text{{ MPa}}\\)). Cuando la diferencia de presión a través de las membranas de las punteaduras supera la presión capilar de Young-Laplace, una microburbuja nuclea la embolia del vaso:</p>
            </div>
            <div class="math-display">$$\\Delta P_{{\\text{{crit}}}} = -\\frac{{4 \\gamma \\cos\\theta}}{{d_{{\\text{{poro}}}}}}, \\qquad \\text{{PLC}}(\\Psi) = \\frac{{100}}{{1 + \\exp\\big[a(\\Psi_{{\\text{{stem}}}} - \\Psi_{{50}})\\big]}}$$</div>
            <div class="paper-note"><b>Umbral de Colapso Vascular:</b> Mantener \\(\\text{{HSM}} = \\Psi_{{\\text{{stem}}}} - \\Psi_{{50}} > +0.60\\text{{ MPa}}\\) previene el fallo hidráulico irreversible del árbol.</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.5 · CURVA DE VULNERABILIDAD WEIBULL-PAMMENTER</span><span>PÉRDIDA DE CONDUCTIVIDAD PLC (%)</span></div>
            <div class="paper-figure-body"><div id="plot-opt-weibull" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Estado vascular instantáneo:</b> El marcador rojo indica el punto de operación actual del xilema respecto al umbral letal \\(\\Psi_{{50}}\\).</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =====================================================================
         VISTA 2: BIOACÚSTICA VEGETAL & FONONES
         ===================================================================== -->
    <section id="view-bioacustica" class="view-section">
      <button class="btn-secondary" onclick="switchDivision('timeline')">🏛️ ← Volver a Cronología (Landing)</button>

      <div class="paper-masthead">
        <div class="paper-pretitle">MONOGRAFÍA CIENTÍFICA INTERACTIVA · BIOFÍSICA FONÓNICA & TRANSDUCCIÓN ACÚSTICA</div>
        <h1 class="paper-headline">Bioacústica Vegetal & Emisión Acústica Ultrasónica: Detección Precoz de Cavitación y Resonancias Celulares</h1>
        <div class="paper-byline">
          <b>Marco Teórico:</b> J. A. Milburn (1966) · M. T. Tyree & M. A. Dixon (1983) · Monica Gagliano (2012) · Alexandre Ponomarenko (2014) &nbsp;|&nbsp;
          <b>Afiliación:</b> Université Grenoble Alpes · Tel Aviv Plant Acoustics · Caltech
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> Investigación mecano-acústica y fonónica de las emisiones acústicas ultrasónicas (UAE, \\(100 - 1000\\text{{ kHz}}\\)) provocadas por la fractura elástica de la columna de agua bajo tensión metaestable en los microvasos xilemáticos.
        </div>
      </div>

      <div style="margin-bottom: 16px;">
        <div class="segmented-group">
          <button class="seg-btn active" onclick="switchSub('bio', 0, this)">Capítulo 1 · Eventos UAE & Ruptura de Meniscos</button>
          <button class="seg-btn" onclick="switchSub('bio', 1, this)">Capítulo 2 · Análisis Tiempo-Frecuencia Wavelet</button>
          <button class="seg-btn" onclick="switchSub('bio', 2, this)">Capítulo 3 · Guías de Onda Fonónicas Anisótropas</button>
        </div>
      </div>

      <div id="bio-sub-0" class="sub-view active">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 2.1 · MECÁNICA DEL CHASQUIDO ULTRASÓNICO</div>
              <h3>Física del Pulso de Cavitación en Microvasos</h3>
              <p>Al romperse el menisco capilar dentro de una traqueida, la pared lignificada elásticamente tensada se relaja en microsegundos, liberando energía elástica que se propaga como un paquete de ondas ultrasónicas (100–350 kHz):</p>
            </div>
            <div class="math-display">$$\\Delta E_{{\\text{{elástica}}}} = \\frac{{1}}{{2}} V_{{\\text{{conduit}}}} \\frac{{\\Delta P^2}}{{K_{{\\text{{agua}}}}}}$$</div>
            <div class="metrics-grid">
              <div class="metric-card"><div class="metric-lbl">Sensores Acoplados</div><div class="metric-val">12 Canales</div><div class="metric-delta">Piezo 500 kHz</div></div>
              <div class="metric-card"><div class="metric-lbl">Tasa de Eventos (UAE)</div><div class="metric-val">16.4 clicks/min</div><div class="metric-delta">Pico térmico</div></div>
            </div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 2.1 · OSCILOGRAMA DE EMISIÓN ACÚSTICA ULTRASÓNICA (UAE)</span><span>BURSTS DE DESCOMPRESIÓN (0 - 100 MS)</span></div>
            <div class="paper-figure-body"><div id="plot-bio-uae" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Diagnóstico acústico in situ:</b> Cada ráfaga de alta frecuencia corresponde a un evento individual de embolia microvascular.</div>
          </div>
        </div>
      </div>

      <div id="bio-sub-1" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 2.2 · ANÁLISIS ESPECTRAL Y DISCRIMINACIÓN DE RUIDO</div>
              <h3>Separación de Cavitación Genuina vs Ruido Ambiental</h3>
              <p>El viento y el roce foliar inducen vibraciones de baja frecuencia (\\(< 30\\text{{ kHz}}\\)). Mediante la Transformada Wavelet Continua (CWT) con ondículas de Daubechies (db4) se aísla la firma pura de cavitación:</p>
            </div>
            <div class="math-display">$$W(a, b) = \\frac{{1}}{{\\sqrt{{a}}}} \\int_{{-\\infty}}^{{\\infty}} x(t) \\, \\psi^*\\left(\\frac{{t - b}}{{a}}\\right) dt$$</div>
            <div class="paper-note"><b>Inmunidad acústica:</b> El filtrado centrado en 185 kHz logra una relación señal-ruido \\(\\text{{SNR}} > +22\\text{{ dB}}\\).</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 2.2 · DENSIDAD ESPECTRAL DE POTENCIA (PSD)</span><span>FILTRO MORLET-DAUBECHIES (10 - 500 KHZ)</span></div>
            <div class="paper-figure-body"><div id="plot-bio-psd" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Firma fonónica diferencial:</b> Pico neto de cavitación a 185 kHz completamente desacoplado del ruido mecánico sub-30 kHz.</div>
          </div>
        </div>
      </div>

      <div id="bio-sub-2" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 2.3 · DINÁMICA FONÓNICA EN MEDIOS POROSOS ANISÓTROPOS</div>
              <h3>Propagación de Ondas Elásticas en Matrices Lignocelulósicas</h3>
              <p>La madera opera como un cristal fonónico ortótropo con tensor de rigidez \\(C_{{ijkl}}\\). La velocidad axial longitudinal triplica la velocidad radial y tangencial:</p>
            </div>
            <div class="math-display">$$\\rho \\frac{{\\partial^2 u_i}}{{\\partial t^2}} = C_{{ijkl}} \\frac{{\\partial^2 u_k}}{{\\partial x_j \\partial x_l}} - \\eta_{{ijkl}} \\frac{{\\partial^3 u_k}}{{\\partial x_j \\partial x_l \\partial t}}, \\qquad \\alpha(f) = \\alpha_0 f^2$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 2.3 · DIAGRAMA POLAR DE VELOCIDADES DE GRUPO ACÚSTICAS</span><span>ANISOTROPÍA ELÁSTICA DEL XILEMA (M/S)</span></div>
            <div class="paper-figure-body"><div id="plot-bio-polar" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Guía de onda vascular:</b> La velocidad axial (\\(V_L \\approx 4500\\text{{ m/s}}\\)) canaliza los pulsos ultrasónicos a lo largo de las fibras del tronco.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =====================================================================
         VISTA 3: CAMPOS INFORMACIONALES & COMPLEJIDAD
         ===================================================================== -->
    <section id="view-informacional" class="view-section">
      <button class="btn-secondary" onclick="switchDivision('timeline')">🏛️ ← Volver a Cronología (Landing)</button>

      <div class="paper-masthead">
        <div class="paper-pretitle">MONOGRAFÍA CIENTÍFICA INTERACTIVA · FÍSICA ESTADÍSTICA & TERMODINÁMICA FUERA DEL EQUILIBRIO</div>
        <h1 class="paper-headline">Campos Informacionales, Flujo Entrópico y Coherencia en Redes Biológicas Autoorganizadas</h1>
        <div class="paper-byline">
          <b>Marco Teórico:</b> Ilya Prigogine (1977) · Claude Shannon (1948) · Thomas Schreiber (2000) · Karl Friston (2010) &nbsp;|&nbsp;
          <b>Afiliación:</b> Santa Fe Institute · Max Planck Institute · Princeton IAS
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> Tratamiento formal de los sistemas biológicos como estructuras disipativas abiertas que operan lejos del equilibrio termodinámico. Se cuantifica el enrutamiento causal mediante la Entropía de Transferencia (\\(T_{{X \\to Y}}\\)), la tasa de producción entrópica de Prigogine (\\(\\sigma\\)) y la Energía Libre Variacional (\\(\\mathcal{{F}}\\)).
        </div>
      </div>

      <div style="margin-bottom: 16px;">
        <div class="segmented-group">
          <button class="seg-btn active" onclick="switchSub('info', 0, this)">Capítulo 1 · Estructuras Disipativas & Producción de Entropía</button>
          <button class="seg-btn" onclick="switchSub('info', 1, this)">Capítulo 2 · Entropía de Transferencia (Causalidad)</button>
          <button class="seg-btn" onclick="switchSub('info', 2, this)">Capítulo 3 · Topología Coherente & Energía Libre</button>
        </div>
      </div>

      <div id="info-sub-0" class="sub-view active">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 3.1 · TERMODINÁMICA FUERA DEL EQUILIBRIO (PRIGOGINE)</div>
              <h3>Estructuras Disipativas y Mantenimiento del Orden Biológico</h3>
              <p>Los sistemas vivos mantienen su orden interno exportando entropía positiva al entorno a través de flujos metabólicos y transpiratorios acoplados:</p>
            </div>
            <div class="math-display">$$\\frac{{dS}}{{dt}} = \\frac{{d_e S}}{{dt}} + \\frac{{d_i S}}{{dt}}, \\qquad \\sigma = \\frac{{d_i S}}{{dt}} = \\sum_k J_k X_k \\ge 0$$</div>
            <div class="metrics-grid">
              <div class="metric-card"><div class="metric-lbl">Producción Entrópica (σ)</div><div class="metric-val">0.35 mW/K·m³</div><div class="metric-delta">Mínimo de Prigogine</div></div>
              <div class="metric-card"><div class="metric-lbl">Exponente de Hurst (H)</div><div class="metric-val">0.78</div><div class="metric-delta">Memoria fractal persistente</div></div>
            </div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 3.1 · TRAYECTORIA DE FASE ENTRÓPICA & ESTADO ESTACIONARIO</span><span>PRODUCCIÓN ENTRÓPICA σ VS FUERZA X</span></div>
            <div class="paper-figure-body"><div id="plot-info-ent" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Atractor biofísico:</b> Convergencia hacia el vértice de mínima disipación entrópica de Onsager-Prigogine.</div>
          </div>
        </div>
      </div>

      <div id="info-sub-1" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 3.2 · CAUSALIDAD INFORMACIONAL EN REDES VIVAS</div>
              <h3>Entropía de Transferencia y Enrutamiento Causal Asimétrico</h3>
              <p>Para medir la dirección causal del flujo de información entre suelo, raíz, tallo, hoja y atmósfera se evalúa la Entropía de Transferencia no lineal de Schreiber:</p>
            </div>
            <div class="math-display">$$T_{{X \\to Y}} = \\sum p\\big(y_{{t+1}}, y_t^{{(k)}}, x_t^{{(l)}}\\big) \\log_2 \\frac{{p\\big(y_{{t+1}} \\mid y_t^{{(k)}}, x_t^{{(l)}}\\big)}}{{p\\big(y_{{t+1}} \\mid y_t^{{(k)}}\\big)}}$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 3.2 · MATRIZ DE ENTROPÍA DE TRANSFERENCIA DIRECCIONAL</span><span>SCHREIBER CAUSALITY MATRIX (BITS/S)</span></div>
            <div class="paper-figure-body"><div id="plot-info-te" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Enrutamiento Causal:</b> Autopista informacional acrópeta (Raíz → Tallo → Hoja: 0.94 y 0.88 bits/s) y acoplamiento con la atmósfera.</div>
          </div>
        </div>
      </div>

      <div id="info-sub-2" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 3.3 · ENERGÍA LIBRE VARIACIONAL & COHERENCIA ESPACIAL</div>
              <h3>Principio de Energía Libre de Friston</h3>
              <p>La red biológica minimiza su energía libre variacional \\(\\mathcal{{F}}\\) para acotar la sorpresa sensorial (entropía de Shannon) y preservar su integridad homeostática:</p>
            </div>
            <div class="math-display">$$\\mathcal{{F}} = \\mathbb{{E}}_q\\big[\\ln q(s) - \\ln p(s, o)\\big] = D_{{\\text{{KL}}}}\\big(q(s)\\,\\|\\,p(s \\mid o)\\big) - \\ln p(o) \\ge -\\ln p(o)$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 3.3 · TOPOLOGÍA COHERENTE DEL CAMPO INFORMACIONAL</span><span>RESONANCIA ESPACIAL DE FLUJOS ENERGÉTICOS</span></div>
            <div class="paper-figure-body"><div id="plot-info-f" style="height:360px;"></div></div>
            <div class="paper-figure-caption"><b>Densidad de Coherencia:</b> Vórtices espaciales de sincronización donde la conductancia hidráulica y la fluorescencia cuántica minimizan la dispersión entrópica.</div>
          </div>
        </div>
      </div>
    </section>

    <!-- =====================================================================
         VISTA 4: FÍSICA FUNDAMENTAL & QED (4 SIMULADORES INTERACTIVOS)
         ===================================================================== -->
    <section id="view-fundamental" class="view-section">
      <button class="btn-secondary" onclick="switchDivision('timeline')">🏛️ ← Volver a Cronología (Landing)</button>

      <div class="paper-masthead">
        <div class="paper-pretitle">MONOGRAFÍA CIENTÍFICA INTERACTIVA · FÍSICA FUNDAMENTAL & QED</div>
        <h1 class="paper-headline">El Universo de un Solo Electrón: De las Líneas de Mundo en Minkowski a la Espuma de Planck</h1>
        <div class="paper-byline">
          <b>Marco Teórico:</b> John A. Wheeler (1940) · Richard Feynman (1949) · Paul Dirac (1928) · Max Planck (1899) &nbsp;|&nbsp;
          <b>Afiliación:</b> Princeton IAS · Caltech · Cambridge
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> ¿Por qué todos los electrones del cosmos poseen idéntica masa, carga negativa y espín semientero con infinita precisión? Esta monografía interactiva examina la hipótesis geométrica de Wheeler de una única hebra temporal cerrada, la formulación relativista de Dirac-Stückelberg-Feynman para la antimateria, el límite de resolución operacional bajo el Principio de Incertidumbre Generalizado (GUP) en la escala de Planck y el propagador causal \\(S_F(p)\\).
        </div>
      </div>

      <div style="margin-bottom: 16px;">
        <div class="segmented-group">
          <button class="seg-btn active" onclick="switchSub('fund', 0, this)">Capítulo 1 · Universo de Wheeler (Línea de Mundo)</button>
          <button class="seg-btn" onclick="switchSub('fund', 1, this)">Capítulo 2 · Escala de Planck (Microscopio & GUP)</button>
          <button class="seg-btn" onclick="switchSub('fund', 2, this)">Capítulo 3 · Ecuación de Dirac (Antimateria)</button>
          <button class="seg-btn" onclick="switchSub('fund', 3, this)">Capítulo 4 · Propagador S_F & Ruptura TCC</button>
        </div>
      </div>

      <!-- Cap 1: Wheeler -->
      <div id="fund-sub-0" class="sub-view active">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 1.1 · INTUICIÓN FÍSICA & EL MISTERIO CUÁNTICO</div>
              <h3>¿Por qué todos los electrones del cosmos son rigurosamente idénticos?</h3>
              <p>En el universo cuántico, todos los electrones poseen exactamente la misma masa, carga eléctrica (\\(-e\\)) y espín (\\(1/2\\)) hasta el último decimal medible.</p>
              <blockquote class="paper-quote">«¡Feynman, ya sé por qué todos los electrones tienen la misma masa y la misma carga!... ¡Porque todos son el mismo electrón!» — John Archibald Wheeler a Richard Feynman (Primavera de 1940)</blockquote>
              <p>Al cortar una única línea de mundo anudada \\(x^\\mu(\\tau)\\) mediante una hipersuperficie espacial de Cauchy \\(\\Sigma_t\\), cada cruce hacia el futuro (\\(dt/d\\tau > 0\\)) se detecta como un electrón \\(e^-\\), y cada tramo retrógrado (\\(dt/d\\tau < 0\\)) como un positrón \\(e^+\\).</p>
            </div>
            <div class="math-display">$$j^\\mu(x) = q \\int_{{-\\infty}}^{{\\infty}} d\\tau \\, \\frac{{dx^\\mu(\\tau)}}{{d\\tau}} \\, \\delta^{{(4)}}\\!\\big(x - x(\\tau)\\big), \\qquad \\partial_\\mu j^\\mu(x) = 0$$</div>
            <div class="math-display">$$Q(t) = \\int_{{\\Sigma_t}} j^0(t, \\vec{{x}})\\,d^3x = -e\\cdot N(e^-) + e\\cdot N(e^+) = \\text{{constante}}$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 1.1 · SIMULADOR DE CORTE DE CAUCHY ESPACIO-TEMPORAL</span><span>LÍNEA DE MUNDO C^∞ EN MINKOWSKI</span></div>
            <div class="paper-figure-body"><iframe id="iframe-wheeler" class="sim-frame" style="height:590px;"></iframe></div>
            <div class="paper-figure-caption"><b>Observación experimental:</b> Arrastra el deslizador temporal \\(t\\) o pulsa <i>«▶ Evolucionar t»</i> para observar la creación y aniquilación de pares en los puntos de retorno temporal.</div>
          </div>
        </div>
      </div>

      <!-- Cap 2: Planck & GUP -->
      <div id="fund-sub-1" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 2.1 · LA BARRERA OPERACIONAL DE PLANCK</div>
              <h3>¿Existe un límite absoluto a la divisibilidad del espacio y el tiempo?</h3>
              <p>Si intentamos resolver distancias inferiores a la longitud de Planck (\\(\\ell_P \\approx 1.62 \\times 10^{{-35}}\\text{{ m}}\\)), la energía del fotón sonda (\\(E \\sim \\hbar c / \\Delta x\\)) concentra tanta masa-energía que su radio de Schwarzschild supera la región a medir (\\(R_S > \\Delta x\\)), colapsando en un microagujero negro:</p>
            </div>
            <div class="math-display">$$\\Delta x \\ge \\frac{{\\hbar}}{{2 \\Delta p}} + \\beta \\ell_P^2 \\frac{{\\Delta p}}{{\\hbar}} \\implies \\Delta x_{{\\text{{mín}}}} = \\sqrt{{2\\beta}}\\,\\ell_P$$</div>
            <div class="paper-note"><b>Espuma Cuántica:</b> El espacio-tiempo deja de ser una variedad diferenciable clásica a escala de Planck.</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 2.1 · MICROSCOPIO CUÁNTICO-GRAVITATORIO & HORIZONTE R_S</span><span>CURVA GUP (Δx vs Δp)</span></div>
            <div class="paper-figure-body"><iframe id="iframe-planck" class="sim-frame" style="height:570px;"></iframe></div>
            <div class="paper-figure-caption"><b>Observación experimental:</b> Desplaza el momento de la sonda desde el régimen de Heisenberg hasta el régimen trans-Planckiano dominado por la gravedad.</div>
          </div>
        </div>
      </div>

      <!-- Cap 3: Dirac -->
      <div id="fund-sub-2" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 3.1 · REINTERPRETACIÓN DE FEYNMAN-STÜCKELBERG</div>
              <h3>De las Energías Negativas de Dirac a la Inversión Temporal</h3>
              <p>Stückelberg (1941) y Feynman (1949) demostraron que un estado de energía negativa propagándose hacia el pasado (\\(-t\\)) es físicamente idéntico a una antipartícula (positrón \\(e^+\\)) con energía positiva propagándose hacia el futuro (\\(+t\\)):</p>
            </div>
            <div class="math-display">$$(i \\gamma^\\mu \\partial_\\mu - m)\\psi(x) = 0, \\qquad \\{\\gamma^\\mu, \\gamma^\\nu\\} = 2\\eta^{{\\mu\\nu}}$$</div>
            <div class="math-display">$$\\psi^{{(-)}}(x) = v^s(p)e^{{+i(E_p t - \\vec{{p}}\\cdot\\vec{{x}})}} \\equiv v^s(p)e^{{-i(E_p(-t) + \\vec{{p}}\\cdot\\vec{{x}})}}, \\qquad q_{{\\text{{eff}}}} = q\\cdot\\operatorname{{sgn}}\\left(\\frac{{dt}}{{d\\tau}}\\right) = +e$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 3.1 · INVERSIÓN TEMPORAL DE LA 4-CORRIENTE (q_eff = +e)</span><span>SIMULADOR DE FASE FERMIÓNICA DE DIRAC</span></div>
            <div class="paper-figure-body"><iframe id="iframe-dirac" class="sim-frame" style="height:385px;"></iframe></div>
            <div class="paper-figure-caption"><b>Observación experimental:</b> Alterna entre modo Electrón (\\(dt/d\\tau > 0\\)) y modo Positrón (\\(dt/d\\tau < 0\\)) para verificar la inversión de fase y carga efectiva.</div>
          </div>
        </div>
      </div>

      <!-- Cap 4: Propagador S_F -->
      <div id="fund-sub-3" class="sub-view">
        <div class="two-col-grid">
          <div>
            <div class="paper-prose-card">
              <div class="paper-pretitle">SECCIÓN 4.1 · PROPAGADOR DE FEYNMAN & ASIMETRÍA DE SÁJAROV</div>
              <h3>¿Por qué colapsó la hebra única y cómo la salvó la Teoría Cuántica de Campos?</h3>
              <p>La objeción de Feynman («¿Dónde están todos los positrones?») demostró que el universo tiene una asimetría leptónica/bariónica (\\(\\eta_B \\approx 6 \\times 10^{{-10}}\\)). En Teoría Cuántica de Campos (TCC), la indistinguibilidad proviene de que todos los electrones son excitaciones del mismo campo cuántico universal \\(\\hat{{\\psi}}(x)\\), cuyo propagador causal desplaza los polos mediante \\(i\\varepsilon\\):</p>
            </div>
            <div class="math-display">$$S_F(p) = \\frac{{i(\\not{{p}} + m)}}{{p^2 - m^2 + i\\varepsilon}} = \\frac{{i(\\gamma^\\mu p_\\mu + m)}}{{(p^0)^2 - (\\vec{{p}}^2 + m^2) + i\\varepsilon}}$$</div>
            <div class="math-display">$$S_F(x - x') = \\int \\frac{{d^3p}}{{(2\\pi)^3 2E_p}} \\Big[ \\theta(t - t')(\\not{{p}} + m)e^{{-ip\\cdot(x-x')}} + \\theta(t' - t)(-\\not{{p}} + m)e^{{+ip\\cdot(x-x')}} \\Big]$$</div>
          </div>
          <div>
            <div class="paper-figure-header"><span>FIGURA 4.1 · PLANO COMPLEJO DE MOMENTOS p⁰ & PRESCRIPCIÓN iε</span><span>CONTORNOS CAUSALES DE JORDAN</span></div>
            <div class="paper-figure-body"><iframe id="iframe-prop" class="sim-frame" style="height:405px;"></iframe></div>
            <div class="paper-figure-caption"><b>Observación experimental:</b> Conmuta entre \\(t > t'\\) (cierre inferior capturando el polo \\(+E_p - i\\varepsilon\\)) y \\(t < t'\\) (cierre superior capturando \\(-E_p + i\\varepsilon\\)).</div>
          </div>
        </div>
      </div>
    </section>

    __LATENT_SECTION_HTML__
    __STATS_SECTION_HTML__
  </div>

  <script>
    const ERAS = __ERAS_JSON__;
    const ALL_MILESTONES = __MILESTONES_JSON__;
    let MILESTONES = ALL_MILESTONES.slice();
    const SIMS = __SIMS_JSON__;
    let currentTheme = 'light';
    let currentEraId = 'all';
    let activeIndex = 0;

    /* =========================================================================
       1. FILTRO DE ERAS PARADIGMÁTICAS + CARRUSEL CON TRACKPAD
       ========================================================================= */
    const track = document.getElementById('carousel-track');
    const yearNodesContainer = document.getElementById('year-nodes');
    const eraFilterBar = document.getElementById('era-filter-bar');
    const counterEl = document.getElementById('slide-counter');
    const splitLabelEl = document.getElementById('split-label');
    const splitEraBadgeEl = document.getElementById('split-era-badge');

    let cards = [];
    let yearNodes = [];

    const ERA_BAND_META = [
      {{ id: 'era1', label: 'I · Clásica & Óptica', span: '250 a.C.–1831', left: 2, width: 31.6 }},
      {{ id: 'era2', label: 'II · Termodinámica', span: '1824–1898', left: 34.0, width: 17.6 }},
      {{ id: 'era3', label: 'III · Cuántica & Rel.', span: '1900–1929', left: 52.0, width: 15.6 }},
      {{ id: 'era4', label: 'IV · Nuclear & QFT', span: '1931–1973', left: 68.0, width: 15.6 }},
      {{ id: 'era5', label: 'V · Frontera', span: '1974–2019', left: 84.0, width: 14.0 }}
    ];

    function initEraButtons() {{
      eraFilterBar.innerHTML = '';
      ERA_BAND_META.forEach(eb => {{
        const btn = document.createElement('button');
        btn.className = 'nl-era-band' + (eb.id === currentEraId ? ' active' : '');
        btn.style.left = eb.left + '%';
        btn.style.width = eb.width + '%';
        btn.innerHTML = `<span class="nl-era-band-title">${{eb.label}}</span><span class="nl-era-band-span">${{eb.span}}</span>`;
        btn.addEventListener('click', () => selectEra(currentEraId === eb.id ? 'all' : eb.id));
        eraFilterBar.appendChild(btn);
      }});
      const allBtn = document.getElementById('era-all-btn');
      if (allBtn) {{
        allBtn.classList.toggle('active', currentEraId === 'all');
        allBtn.textContent = 'Todas (' + ALL_MILESTONES.length + ')';
      }}
    }}

    function updateEraBanner(eraId) {{
      const era = ERAS.find(e => e.id === eraId) || ERAS[0];
      document.getElementById('era-box-span').textContent = era.span + ' · ' + MILESTONES.length + ' HITOS EN CARRUSEL';
      document.getElementById('era-box-title').textContent = era.title;
      document.getElementById('era-box-desc').textContent = era.desc;
    }}

    // Escala temporal no lineal alineada 1:1 con las 5 bandas de Era: 250 a.C. -> Contemporaneidad
    const NL_ANCHORS = [
      [-250, 2],
      [1831, 34],
      [1900, 52],
      [1930, 68],
      [1974, 84],
      [2025, 98]
    ];

    function yearToPercent(y) {{
      const val = (typeof y === 'number' && !isNaN(y)) ? y : 1900;
      if (val <= NL_ANCHORS[0][0]) return NL_ANCHORS[0][1];
      for (let i = 0; i < NL_ANCHORS.length - 1; i++) {{
        const [y0, p0] = NL_ANCHORS[i];
        const [y1, p1] = NL_ANCHORS[i + 1];
        if (val <= y1) {{
          return p0 + ((val - y0) / (y1 - y0)) * (p1 - p0);
        }}
      }}
      return NL_ANCHORS[NL_ANCHORS.length - 1][1];
    }}

    function initNonlinearTicks() {{
      const ticksLayer = document.getElementById('nl-ticks-layer');
      if (!ticksLayer) return;
      ticksLayer.innerHTML = '';
      const ticks = [
        {{ y: -250, label: '250 a.C.' }},
        {{ y: 1831, label: '1831' }},
        {{ y: 1900, label: '1900' }},
        {{ y: 1930, label: '1930' }},
        {{ y: 1974, label: '1974' }},
        {{ y: 2025, label: 'Contemporaneidad' }}
      ];
      ticks.forEach(tk => {{
        const el = document.createElement('div');
        el.className = 'nl-tick';
        el.style.left = yearToPercent(tk.y) + '%';
        el.innerHTML = `<div class="nl-tick-mark"></div><div class="nl-tick-label">${{tk.label}}</div>`;
        ticksLayer.appendChild(el);
      }});
    }}
    initNonlinearTicks();

    function buildCarouselDom() {{
      track.innerHTML = '';
      yearNodesContainer.innerHTML = '';
      let prevPct = -999;
      let staggerStep = 0;
      const staggerOffsets = [0, -9, 9, -15, 15];

      MILESTONES.forEach((m, idx) => {{
        const pct = yearToPercent(m.sort_year);
        if (Math.abs(pct - prevPct) < 1.35) {{
          staggerStep = (staggerStep + 1) % staggerOffsets.length;
        }} else {{
          staggerStep = 0;
        }}
        prevPct = pct;
        const yOff = staggerOffsets[staggerStep];

        const node = document.createElement('div');
        node.className = 'tl-dot' + (idx === 0 ? ' active' : '');
        node.style.left = pct.toFixed(3) + '%';
        node.style.top = `calc(50% + ${{yOff}}px)`;
        node.innerHTML = `<div class="tl-dot-tooltip">${{m.year}} · ${{m.author}}</div>`;
        node.addEventListener('click', () => scrollToSlide(idx));
        yearNodesContainer.appendChild(node);

        const card = document.createElement('div');
        card.className = 'carousel-card' + (idx === 0 ? ' active' : '');
        const shortEra = (m.era_name || '').split('·')[0].trim();
        card.innerHTML = `
          <img class="c-thumb" src="${{m.image_url}}" alt="${{m.author}}">
          <div class="c-body">
            <span class="c-era-tag">${{shortEra}}</span>
            <div class="c-meta-top">
              <span class="c-year">${{m.year}}</span>
              <span class="c-focus-pill">EN FOCO</span>
            </div>
            <div class="c-author">${{m.author}}</div>
            <div class="c-work">${{m.work}}</div>
          </div>
        `;
        card.addEventListener('click', () => scrollToSlide(idx));
        track.appendChild(card);
      }});
      cards = Array.from(track.querySelectorAll('.carousel-card'));
      yearNodes = Array.from(yearNodesContainer.querySelectorAll('.tl-dot'));
    }}

    let currentSearchQuery = '';

    function applyMilestoneFilters() {{
      const q = currentSearchQuery.trim().toLowerCase();
      MILESTONES = ALL_MILESTONES.filter(m => {{
        const matchEra = (currentEraId === 'all') || (m.era_id === currentEraId);
        if (!matchEra) return false;
        if (!q) return true;
        const haystack = [
          m.year, m.author, m.work, m.category, m.era_name,
          m.summary, m.crisis_previa, m.experimento_clave, m.legacy, m.institution
        ].join(' ').toLowerCase();
        return haystack.includes(q);
      }});
      if (MILESTONES.length === 0) {{
        MILESTONES = ALL_MILESTONES.slice(0, 1);
      }}
      initEraButtons();
      updateEraBanner(currentEraId);
      buildCarouselDom();
      activeIndex = 0;
      track.scrollTo({{ left: 0, behavior: 'auto' }});
      renderDetail(0);
    }}

    function selectEra(eraId) {{
      currentEraId = eraId;
      applyMilestoneFilters();
    }}

    function onSearchMilestones(val) {{
      currentSearchQuery = val || '';
      applyMilestoneFilters();
    }}

    function renderDetail(idx) {{
      const m = MILESTONES[idx];
      if (!m) return;
      const readoutEl = document.getElementById('nl-active-readout');
      if (readoutEl) readoutEl.textContent = m.year + ' · ' + m.author;
      counterEl.textContent = String(idx + 1).padStart(2, '0') + ' / ' + String(MILESTONES.length).padStart(2, '0');
      splitLabelEl.textContent = 'Expediente Documental: ' + m.year + ' · ' + m.author;
      splitEraBadgeEl.textContent = m.era_name || m.category;

      document.getElementById('detail-img').src = m.image_url;
      document.getElementById('detail-img').alt = m.author;
      document.getElementById('detail-caption').textContent = m.image_caption;
      document.getElementById('detail-institution').textContent = m.institution || '';
      document.getElementById('detail-collaborators').textContent = m.collaborators || '';

      const linkEl = document.getElementById('detail-link');
      linkEl.href = m.primary_url;
      linkEl.textContent = '📖 ' + m.primary_label;
      document.getElementById('detail-quote').textContent = m.quote;
      document.getElementById('detail-experiment').textContent = m.experimento_clave || '';

      document.getElementById('detail-pretitle').textContent = (m.era_name ? m.era_name + ' · ' : '') + m.category + ' · AÑO ' + m.year;
      document.getElementById('detail-headline').textContent = m.author + ' (' + m.year + ')';
      document.getElementById('detail-work').textContent = m.work;
      document.getElementById('detail-crisis').textContent = m.crisis_previa || '';
      document.getElementById('detail-summary').textContent = m.summary;
      document.getElementById('detail-eq-notes').textContent = m.eq_notes;
      document.getElementById('detail-legacy').textContent = m.legacy;

      const termsUl = document.getElementById('detail-eq-terms');
      termsUl.innerHTML = '';
      (m.eq_terms || []).forEach(t => {{
        const li = document.createElement('li');
        const parts = t.split(':');
        if (parts.length > 1) {{
          const sym = document.createElement('b');
          sym.style.color = 'var(--text-primary)';
          sym.textContent = parts[0] + ': ';
          li.appendChild(sym);
          li.appendChild(document.createTextNode(parts.slice(1).join(':').trim()));
        }} else {{
          li.textContent = t;
        }}
        termsUl.appendChild(li);
      }});

      const labConn = m.lab_connection || {{ div: 'fundamental', label: 'Explorar Laboratorio →', reason: '' }};
      document.getElementById('detail-lab-reason').textContent = labConn.reason;
      const labBtn = document.getElementById('detail-lab-btn');
      labBtn.textContent = '🔬 ' + labConn.label;
      labBtn.onclick = () => switchDivision(labConn.div);

      const mathEl = document.getElementById('detail-math');
      const mathSecEl = document.getElementById('detail-math-sec');
      if (window.katex) {{
        katex.render(m.equation, mathEl, {{ displayMode: true, throwOnError: false }});
        if (m.equation_secondary) {{
          mathSecEl.style.display = 'block';
          katex.render(m.equation_secondary, mathSecEl, {{ displayMode: true, throwOnError: false }});
        }} else {{
          mathSecEl.style.display = 'none';
        }}
      }}
      if (window.renderMathInElement) {{
        renderMathInElement(document.getElementById('two-column-study'), {{
          delimiters: [
            {{ left: '$$', right: '$$', display: true }},
            {{ left: '$', right: '$', display: false }},
            {{ left: '\\\\(', right: '\\\\)', display: false }}
          ],
          throwOnError: false
        }});
      }}
    }}

    initEraButtons();
    updateEraBanner('all');
    buildCarouselDom();

    function setActiveSlide(idx) {{
      if (idx < 0 || idx >= MILESTONES.length) return;
      activeIndex = idx;
      cards.forEach((c, i) => c.classList.toggle('active', i === idx));
      yearNodes.forEach((n, i) => n.classList.toggle('active', i === idx));
      const m = MILESTONES[idx];
      const readoutEl = document.getElementById('nl-active-readout');
      if (readoutEl && m) {{
        readoutEl.textContent = m.year + ' · ' + m.author;
      }}
      renderDetail(idx);
    }}

    let isProgrammaticScroll = false;
    let progScrollTimer = null;

    function scrollToSlide(idx) {{
      const targetIndex = (idx + MILESTONES.length) % MILESTONES.length;
      const card = cards[targetIndex];
      if (!card) return;
      isProgrammaticScroll = true;
      if (progScrollTimer) clearTimeout(progScrollTimer);
      progScrollTimer = setTimeout(() => {{ isProgrammaticScroll = false; }}, 480);

      const trackCenter = track.clientWidth / 2;
      const cardCenter = card.offsetLeft + card.offsetWidth / 2;
      track.scrollTo({{ left: cardCenter - trackCenter, behavior: 'smooth' }});
      setActiveSlide(targetIndex);
    }}

    let ticking = false;
    track.addEventListener('scroll', () => {{
      if (isProgrammaticScroll) return;
      if (!ticking) {{
        window.requestAnimationFrame(() => {{
          const trackRect = track.getBoundingClientRect();
          const centerX = trackRect.left + trackRect.width / 2;
          let closestIdx = activeIndex;
          let minDistance = Infinity;
          cards.forEach((card, i) => {{
            const r = card.getBoundingClientRect();
            const dist = Math.abs(centerX - (r.left + r.width / 2));
            if (dist < minDistance) {{ minDistance = dist; closestIdx = i; }}
          }});
          if (closestIdx !== activeIndex) setActiveSlide(closestIdx);
          ticking = false;
        }});
        ticking = true;
      }}
    }}, {{ passive: true }});

    document.getElementById('carousel-shell').addEventListener('wheel', (e) => {{
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) {{
        if (!track.contains(e.target)) {{ track.scrollLeft += e.deltaX; e.preventDefault(); }}
      }} else if (Math.abs(e.deltaY) > 4 && track.contains(e.target)) {{
        track.scrollLeft += e.deltaY;
        e.preventDefault();
      }}
    }}, {{ passive: false }});

    /* =========================================================================
       2. NAVEGACIÓN DE DIVISIONES, CAPÍTULOS Y TEMA CLARO / OSCURO
       ========================================================================= */
    function loadSimulators() {{
      const suffix = currentTheme === 'light' ? '_light' : '_dark';
      document.getElementById('iframe-wheeler').srcdoc = SIMS['wheeler' + suffix];
      document.getElementById('iframe-planck').srcdoc = SIMS['planck' + suffix];
      document.getElementById('iframe-dirac').srcdoc = SIMS['dirac' + suffix];
      document.getElementById('iframe-prop').srcdoc = SIMS['prop' + suffix];
    }}

    let prevBaseTheme = 'light';

    function toggleStarryTheme() {{
      if (currentTheme === 'starry') {{
        setTheme(prevBaseTheme || 'light');
      }} else {{
        prevBaseTheme = currentTheme;
        setTheme('starry');
      }}
    }}

    function setTheme(theme) {{
      if (theme !== 'starry') prevBaseTheme = theme;
      currentTheme = theme;
      document.documentElement.setAttribute('data-theme', theme);
      document.querySelectorAll('#theme-switcher .seg-btn').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-theme-val') === theme);
      }});
      const starryBtn = document.getElementById('starry-square-btn');
      if (starryBtn) starryBtn.classList.toggle('active', theme === 'starry');
      if (typeof syncStarryCanvas === 'function') syncStarryCanvas();
      loadSimulators();
      updateOptica();
      renderBioCharts();
      renderInfoCharts();
      renderExperimentCharts();
      renderStatsCharts();
      const prismCss = document.getElementById('prism-theme-css');
      if (prismCss) {{
        prismCss.href = theme === 'light'
          ? 'https://cdn.jsdelivr.net/npm/prismjs@1.29.0/themes/prism.min.css'
          : 'https://cdn.jsdelivr.net/npm/prismjs@1.29.0/themes/prism-tomorrow.min.css';
      }}
    }}

    // Motor de partículas fluidas de La Noche Estrellada (activo solo en data-theme="starry")
    let starryAnimId = null;
    const sCanvas = document.getElementById('starry-fluid-canvas');
    const sCtx = sCanvas ? sCanvas.getContext('2d') : null;
    const sParticles = [];
    const sVortices = [
      {{ x: 0.25, y: 0.30, r: 220, s: 1.4 }},
      {{ x: 0.55, y: 0.42, r: 280, s: -1.6 }},
      {{ x: 0.82, y: 0.20, r: 190, s: 1.8 }},
      {{ x: 0.40, y: 0.72, r: 240, s: 1.2 }}
    ];
    if (sCanvas) {{
      const resizeSCanvas = () => {{ sCanvas.width = window.innerWidth; sCanvas.height = window.innerHeight; }};
      window.addEventListener('resize', resizeSCanvas);
      resizeSCanvas();
      for (let i = 0; i < 160; i++) {{
        sParticles.push({{
          x: Math.random() * window.innerWidth,
          y: Math.random() * window.innerHeight,
          len: 8 + Math.random() * 16,
          speed: 0.5 + Math.random() * 1.1,
          col: Math.random() > 0.28 ? 'rgba(125, 211, 252, 0.38)' : 'rgba(253, 224, 71, 0.48)',
          w: 1.0 + Math.random() * 1.4
        }});
      }}
    }}
    function drawStarryStep() {{
      if (currentTheme !== 'starry' || !sCtx) {{ starryAnimId = null; return; }}
      const W = sCanvas.width, H = sCanvas.height;
      sCtx.clearRect(0, 0, W, H);
      for (const p of sParticles) {{
        let vx = 0.7, vy = 0.08 * Math.sin(p.x * 0.008);
        for (const v of sVortices) {{
          const dx = p.x - v.x * W, dy = p.y - v.y * H;
          const d2 = dx*dx + dy*dy;
          if (d2 < v.r * v.r) {{
            const f = (1 - Math.sqrt(d2) / v.r) * v.s;
            vx += (-dy / (Math.sqrt(d2) + 12)) * f;
            vy += (dx / (Math.sqrt(d2) + 12)) * f;
          }}
        }}
        const norm = Math.hypot(vx, vy) || 1;
        const nx = p.x + (vx / norm) * p.speed;
        const ny = p.y + (vy / norm) * p.speed;
        sCtx.beginPath();
        sCtx.strokeStyle = p.col;
        sCtx.lineWidth = p.w;
        sCtx.lineCap = 'round';
        sCtx.moveTo(p.x, p.y);
        sCtx.lineTo(p.x - (vx / norm) * p.len, p.y - (vy / norm) * p.len);
        sCtx.stroke();
        p.x = (nx + W) % W;
        p.y = (ny + H) % H;
      }}
      starryAnimId = requestAnimationFrame(drawStarryStep);
    }}
    function syncStarryCanvas() {{
      if (currentTheme === 'starry' && !starryAnimId) {{
        starryAnimId = requestAnimationFrame(drawStarryStep);
      }} else if (currentTheme !== 'starry' && starryAnimId) {{
        cancelAnimationFrame(starryAnimId);
        starryAnimId = null;
      }}
    }}

    const DIV_SLUGS = {{
      timeline: 'cronologia',
      optica: 'ecologia-y-luz',
      bioacustica: 'bioacustica',
      informacional: 'campos-informacionales',
      fundamental: 'fisica-fundamental',
      latente: 'dinamica-latente',
      estadistica: 'estadistica-y-metodos'
    }};
    const SLUG_TO_DIV = Object.fromEntries(Object.entries(DIV_SLUGS).map(([k, v]) => [v, k]));
    const SUB_SLUGS = {{
      opt: ['spac', 'prospect-sail', 'sif', 'tseb', 'weibull'],
      bio: ['cavitacion', 'wavelets', 'fonones'],
      info: ['prigogine', 'entropia-transferencia', 'energia-libre'],
      fund: ['wheeler', 'planck-gup', 'dirac', 'propagador-feynman'],
      lat: ['grafo-flujo', 'teoria-pytorch', 'simulador-lazo-abierto', 'laboratorio-figuras', 'repositorio-ide', 'ensamblador-tex'],
      est: ['atlas-r', 'errores', 'muestreo-imputacion', 'variedades']
    }};
    const DIV_TO_PREFIX = {{ optica: 'opt', bioacustica: 'bio', informacional: 'info', fundamental: 'fund', latente: 'lat', estadistica: 'est' }};
    let activeSubIdx = {{ opt: 0, bio: 0, info: 0, fund: 0, lat: 0, est: 0 }};

    function setHashSlug(path) {{
      const clean = '#/' + path.replace(/^#?\\/+/, '');
      if (window.location.hash !== clean) {{
        history.replaceState(null, '', clean);
      }}
    }}

    const NAV_DIVISIONS = [
      {{ id: 'optica', label: '🌿 Ecología y Luz' }},
      {{ id: 'bioacustica', label: '🔊 Bioacústica' }},
      {{ id: 'informacional', label: '🌐 Campos Informacionales' }},
      {{ id: 'fundamental', label: '⚛️ Física Fundamental' }},
      {{ id: 'latente', label: '🧠 Dinámica Latente' }},
      {{ id: 'estadistica', label: '📊 Estadística & Métodos' }}
    ];
    let currentDivisionName = 'timeline';

    function toggleNavDropdown(ev) {{
      if (ev) ev.stopPropagation();
      const wrap = document.getElementById('nav-hybrid-wrap');
      if (wrap) wrap.classList.toggle('open');
    }}

    function closeNavDropdown() {{
      const wrap = document.getElementById('nav-hybrid-wrap');
      if (wrap) wrap.classList.remove('open');
    }}

    function cycleDivision(delta) {{
      closeNavDropdown();
      const idx = NAV_DIVISIONS.findIndex(d => d.id === currentDivisionName);
      let nextIdx;
      if (idx === -1) {{
        nextIdx = delta > 0 ? 0 : NAV_DIVISIONS.length - 1;
      }} else {{
        nextIdx = (idx + delta + NAV_DIVISIONS.length) % NAV_DIVISIONS.length;
      }}
      switchDivision(NAV_DIVISIONS[nextIdx].id);
    }}

    document.addEventListener('click', (e) => {{
      const wrap = document.getElementById('nav-hybrid-wrap');
      if (wrap && !wrap.contains(e.target)) closeNavDropdown();
    }});
    document.addEventListener('keydown', (e) => {{
      if (e.key === 'Escape') closeNavDropdown();
    }});

    function switchDivision(divName, skipHash) {{
      closeNavDropdown();
      document.querySelectorAll('.view-section').forEach(sec => sec.classList.remove('active'));
      const target = document.getElementById('view-' + divName);
      if (!target) return;
      target.classList.add('active');
      currentDivisionName = divName;

      const trigger = document.getElementById('nav-dropdown-trigger');
      const labelEl = document.getElementById('nav-current-label');
      const foundDiv = NAV_DIVISIONS.find(d => d.id === divName);
      if (labelEl) {{
        labelEl.textContent = foundDiv ? foundDiv.label : '☰ Divisiones del Lab';
      }}
      if (trigger) {{
        trigger.classList.toggle('in-division', Boolean(foundDiv));
      }}
      document.querySelectorAll('.nav-drop-item').forEach(btn => {{
        btn.classList.toggle('active', btn.getAttribute('data-div') === divName);
      }});

      if (!skipHash) {{
        const divSlug = DIV_SLUGS[divName] || 'cronologia';
        const prefix = DIV_TO_PREFIX[divName];
        if (prefix && SUB_SLUGS[prefix]) {{
          const subSlug = SUB_SLUGS[prefix][activeSubIdx[prefix] || 0];
          setHashSlug(divSlug + '/' + subSlug);
        }} else {{
          setHashSlug(divSlug);
        }}
      }}
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
      setTimeout(() => {{
        window.dispatchEvent(new Event('resize'));
        if (divName === 'optica') updateOptica();
        if (divName === 'bioacustica') renderBioCharts();
        if (divName === 'informacional') renderInfoCharts();
        if (divName === 'latente') renderExperimentCharts();
        if (divName === 'estadistica') renderStatsCharts();
      }}, 60);
    }}

    function switchSub(prefix, idx, btnEl, skipHash) {{
      activeSubIdx[prefix] = idx;
      const parent = btnEl ? btnEl.parentElement : document.querySelector(`#view-${{Object.keys(DIV_TO_PREFIX).find(k => DIV_TO_PREFIX[k] === prefix)}} .segmented-group`);
      if (parent) {{
        parent.querySelectorAll('.seg-btn').forEach((b, i) => b.classList.toggle('active', btnEl ? b === btnEl : i === idx));
      }}
      document.querySelectorAll(`[id^="${{prefix}}-sub-"]`).forEach(el => el.classList.remove('active'));
      const subEl = document.getElementById(`${{prefix}}-sub-${{idx}}`);
      if (subEl) subEl.classList.add('active');
      if (!skipHash) {{
        const divName = Object.keys(DIV_TO_PREFIX).find(k => DIV_TO_PREFIX[k] === prefix);
        if (divName) setHashSlug(DIV_SLUGS[divName] + '/' + SUB_SLUGS[prefix][idx]);
      }}
      setTimeout(() => window.dispatchEvent(new Event('resize')), 50);
    }}

    function applyHashRoute() {{
      const raw = (window.location.hash || '').replace(/^#\\/?/, '').trim();
      if (!raw) return;
      const parts = raw.split('/').filter(Boolean);
      const divName = SLUG_TO_DIV[parts[0]];
      if (!divName) return;
      if (divName === 'latente') {{
        const subSlug = parts[1];
        const tabIdx = subSlug ? SUB_SLUGS.lat.indexOf(subSlug) : 0;
        const resolvedIdx = tabIdx >= 0 ? tabIdx : 0;
        const btns = document.querySelectorAll('#latente-nav .seg-btn');
        if (btns[resolvedIdx]) switchLatentTab(resolvedIdx, btns[resolvedIdx], true);
        if (resolvedIdx === 5 && parts[2]) {{
          const mode = parts[2] === 'codigo' ? 'source' : 'rendered';
          const modeBtns = document.querySelectorAll('#lat-tex-mode .seg-btn');
          const modeBtn = mode === 'source' ? modeBtns[1] : modeBtns[0];
          if (modeBtn) setTexViewMode(mode, modeBtn, true);
        }}
      }} else if (DIV_TO_PREFIX[divName] && parts[1]) {{
        const prefix = DIV_TO_PREFIX[divName];
        const subIdx = SUB_SLUGS[prefix].indexOf(parts[1]);
        if (subIdx >= 0) {{
          const btns = document.querySelectorAll(`#view-${{divName}} .segmented-group .seg-btn`);
          if (btns[subIdx]) switchSub(prefix, subIdx, btns[subIdx], true);
        }}
      }}
      switchDivision(divName, true);
    }}
    window.addEventListener('hashchange', applyHashRoute);

    /* =========================================================================
       3. MOTOR BIOFÍSICO Y GRÁFICOS PLOTLY.JS DINÁMICOS
       ========================================================================= */
    function getPlotlyLayout(xTitle, yTitle) {{
      const isLight = currentTheme === 'light';
      return {{
        margin: {{ t: 24, r: 20, b: 48, l: 58 }},
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: isLight ? '#FFFFFF' : 'rgba(6,11,20,0.65)',
        font: {{ color: isLight ? '#334155' : '#CBD5E1', family: '-apple-system, BlinkMacSystemFont, sans-serif' }},
        xaxis: {{ title: xTitle, gridcolor: isLight ? 'rgba(0,0,0,0.07)' : 'rgba(255,255,255,0.06)' }},
        yaxis: {{ title: yTitle, gridcolor: isLight ? 'rgba(0,0,0,0.07)' : 'rgba(255,255,255,0.06)' }},
        legend: {{ orientation: 'h', y: 1.12 }}
      }};
    }}

    function updateOptica() {{
      const especie = document.getElementById('opt-especie').value;
      const psi50 = parseFloat(document.getElementById('opt-psi50').value);
      const vpd = parseFloat(document.getElementById('opt-vpd').value);
      const rg = parseFloat(document.getElementById('opt-rg').value);
      const psiSoil = parseFloat(document.getElementById('opt-psisoil').value);

      document.getElementById('lbl-psi50').textContent = psi50.toFixed(1);
      document.getElementById('lbl-vpd').textContent = vpd.toFixed(1);
      document.getElementById('lbl-rg').textContent = rg.toFixed(0);
      document.getElementById('lbl-psisoil').textContent = psiSoil.toFixed(2);

      const aWeibull = especie === 'avellano' ? 3.2 : (especie === 'vid' ? 2.5 : 3.8);
      const lai = especie === 'avellano' ? 3.5 : (especie === 'vid' ? 2.2 : 2.9);
      const psiStem = psiSoil - 0.22 * vpd - 0.0005 * rg;
      const hsm = psiStem - psi50;
      const plc = 100.0 / (1.0 + Math.exp(aWeibull * (psiStem - psi50)));
      const fracAp = Math.max(0.05, Math.min(1.0, 1.0 - plc / 100.0));
      const gs = 0.38 * fracAp;
      const tc = 32.5 + (rg - 600) * 0.004 - 3.2 * fracAp;
      const phiPsii = 0.72 * fracAp;
      const phiSif = 0.015 + 0.025 * fracAp;
      const ewt = Math.max(0.004, Math.min(0.025, 0.016 * (1.0 - 0.18 * Math.abs(psiSoil))));

      document.getElementById('m-psistem').textContent = psiStem.toFixed(2) + ' MPa';
      document.getElementById('m-hsm').textContent = 'HSM: ' + (hsm >= 0 ? '+' : '') + hsm.toFixed(2) + ' MPa';
      document.getElementById('m-plc').textContent = plc.toFixed(1) + ' %';
      document.getElementById('m-gs').textContent = gs.toFixed(3) + ' mol/m²s';
      document.getElementById('m-tc').textContent = 'T_canopia: ' + tc.toFixed(1) + ' °C';
      document.getElementById('m-phipsii').textContent = phiPsii.toFixed(3);
      document.getElementById('m-phisif').textContent = 'Φ_SIF: ' + phiSif.toFixed(3);

      const isLight = currentTheme === 'light';
      const lineCol = isLight ? '#0284C7' : '#38BDF8';

      // 1. SPAC
      Plotly.react('plot-opt-spac', [{{
        x: ['Suelo', 'Raíz', 'Xilema Tallo', 'Hoja'],
        y: [psiSoil, psiSoil - 0.25, psiStem, psiStem - 0.35],
        type: 'scatter', mode: 'lines+markers',
        line: {{ color: lineCol, width: 3 }},
        marker: {{ size: 10, color: '#E11D48' }},
        name: 'Potencial Ψ (MPa)'
      }}], getPlotlyLayout('Compartimento Vascular SPAC', 'Potencial Hídrico Ψ (MPa)'), {{ responsive: true }});

      // 2. PROSPECT-SAIL
      const wl = [], refl = [];
      for (let w = 400; w <= 2400; w += 15) {{
        wl.push(w);
        const rVis = 0.08 + 0.12 * Math.exp(-Math.pow((w - 550)/65, 2));
        const rRe = 0.45 / (1.0 + Math.exp(-(w - 715)/25));
        const absW = (ewt / 0.015) * (
          0.15 * Math.exp(-Math.pow((w - 970)/40, 2)) +
          0.28 * Math.exp(-Math.pow((w - 1200)/60, 2)) +
          0.45 * Math.exp(-Math.pow((w - 1450)/80, 2)) +
          0.55 * Math.exp(-Math.pow((w - 1940)/90, 2))
        );
        refl.push(Math.max(0.015, Math.min(0.88, rVis + rRe - absW)));
      }}
      Plotly.react('plot-opt-rtm', [{{
        x: wl, y: refl, type: 'scatter', mode: 'lines',
        line: {{ color: lineCol, width: 2.5 }}, name: 'Reflectancia R(λ)'
      }}], getPlotlyLayout('Longitud de onda (nm)', 'Reflectancia Espectral'), {{ responsive: true }});

      // 3. SIF
      const sifWl = [], sifVal = [];
      for (let w = 650; w <= 850; w += 2) {{
        sifWl.push(w);
        const p685 = 1.4 * Math.exp(-Math.pow((w - 685)/15, 2)) * (1 - 0.75 * Math.exp(-0.5 * lai));
        const p740 = 2.2 * Math.exp(-Math.pow((w - 740)/28, 2)) * (1 - Math.exp(-0.45 * lai));
        sifVal.push((p685 + p740) * (phiSif / 0.04) * (rg / 900.0));
      }}
      Plotly.react('plot-opt-sif', [{{
        x: sifWl, y: sifVal, type: 'scatter', mode: 'lines',
        line: {{ color: '#D97706', width: 2.8 }}, name: 'Emisión SIF'
      }}], getPlotlyLayout('Longitud de onda (nm)', 'Radiancia SIF (mW/m²/sr/nm)'), {{ responsive: true }});

      // 4. TSEB
      const trFlux = rg * 0.52 * fracAp;
      Plotly.react('plot-opt-tseb', [
        {{ x: ['Radiación Neta (Rn)', 'Calor Latente (λE)', 'Calor Sensible (H)', 'Suelo (G)'], y: [rg*0.72, trFlux, rg*0.72 - trFlux, 0], type: 'bar', name: 'Canopia Vegetal', marker: {{ color: lineCol }} }},
        {{ x: ['Radiación Neta (Rn)', 'Calor Latente (λE)', 'Calor Sensible (H)', 'Suelo (G)'], y: [rg*0.28, 25, rg*0.28 - 90, 65], type: 'bar', name: 'Suelo Desnudo', marker: {{ color: '#D97706' }} }}
      ], Object.assign(getPlotlyLayout('Componente de Balance', 'Flujo de Energía (W/m²)'), {{ barmode: 'group' }}), {{ responsive: true }});

      // 5. Weibull
      const pAx = [], plcAx = [];
      for (let p = -6.0; p <= 0; p += 0.05) {{
        pAx.push(p);
        plcAx.push(100.0 / (1.0 + Math.exp(aWeibull * (p - psi50))));
      }}
      Plotly.react('plot-opt-weibull', [
        {{ x: pAx, y: plcAx, type: 'scatter', mode: 'lines', line: {{ color: lineCol, width: 3 }}, name: 'Curva PLC (%)' }},
        {{ x: [psiStem], y: [plc], type: 'scatter', mode: 'markers', marker: {{ size: 13, color: '#E11D48' }}, name: 'Estado Operativo' }}
      ], getPlotlyLayout('Tensión Xilemática (MPa)', 'Pérdida de Conductividad PLC (%)'), {{ responsive: true }});
    }}

    function renderBioCharts() {{
      const isLight = currentTheme === 'light';
      const lineCol = isLight ? '#0284C7' : '#38BDF8';

      // UAE
      const tMs = [], sig = [];
      for (let i = 0; i <= 500; i++) {{
        const t = i * 0.2;
        tMs.push(t);
        const b1 = 1.4 * Math.exp(-Math.pow((t - 24)/1.4, 2)) * Math.sin(2 * Math.PI * 0.42 * t);
        const b2 = 2.1 * Math.exp(-Math.pow((t - 58)/1.0, 2)) * Math.sin(2 * Math.PI * 0.50 * t);
        const b3 = 1.1 * Math.exp(-Math.pow((t - 82)/1.6, 2)) * Math.sin(2 * Math.PI * 0.38 * t);
        sig.push(b1 + b2 + b3 + (Math.sin(i * 12.3) * 0.03));
      }}
      Plotly.react('plot-bio-uae', [{{
        x: tMs, y: sig, type: 'scatter', mode: 'lines', line: {{ color: lineCol, width: 1.8 }}, name: 'Señal UAE'
      }}], getPlotlyLayout('Tiempo de Adquisición (ms)', 'Amplitud Piezoeléctrica (V)'), {{ responsive: true }});

      // PSD
      const freqs = [], pNoise = [], pCav = [];
      for (let f = 5; f <= 500; f += 3) {{
        freqs.push(f);
        pNoise.push(0.8 * Math.exp(-f / 25.0));
        pCav.push(2.4 * Math.exp(-Math.pow((f - 185)/35.0, 2)));
      }}
      Plotly.react('plot-bio-psd', [
        {{ x: freqs, y: pNoise, type: 'scatter', mode: 'lines', line: {{ color: '#64748B', dash: 'dash', width: 2 }}, name: 'Ruido Viento (<30 kHz)' }},
        {{ x: freqs, y: pCav, type: 'scatter', mode: 'lines', line: {{ color: lineCol, width: 3 }}, name: 'Cavitación Xilema (185 kHz)' }}
      ], getPlotlyLayout('Frecuencia (kHz)', 'Densidad Espectral (dB/Hz)'), {{ responsive: true }});

      // Polar
      const theta = [], rPolar = [];
      for (let a = 0; a <= 360; a += 3) {{
        theta.push(a);
        const rad = a * Math.PI / 180;
        rPolar.push(1800 + 2700 * Math.pow(Math.cos(rad), 2));
      }}
      Plotly.react('plot-bio-polar', [{{
        type: 'scatterpolar', r: rPolar, theta: theta, mode: 'lines', fill: 'toself',
        fillcolor: isLight ? 'rgba(2, 132, 199, 0.15)' : 'rgba(56, 189, 248, 0.14)',
        line: {{ color: lineCol, width: 3 }}, name: 'Velocidad de Grupo (m/s)'
      }}], {{
        margin: {{ t: 25, r: 25, b: 25, l: 25 }},
        paper_bgcolor: 'rgba(0,0,0,0)',
        font: {{ color: isLight ? '#334155' : '#CBD5E1' }},
        polar: {{
          bgcolor: isLight ? '#FFFFFF' : 'rgba(6,11,20,0.65)',
          radialaxis: {{ visible: true, range: [0, 5000], gridcolor: isLight ? 'rgba(0,0,0,0.08)' : 'rgba(255,255,255,0.08)' }},
          angularaxis: {{ gridcolor: isLight ? 'rgba(0,0,0,0.08)' : 'rgba(255,255,255,0.08)' }}
        }}
      }}, {{ responsive: true }});
    }}

    function renderInfoCharts() {{
      const isLight = currentTheme === 'light';
      const lineCol = isLight ? '#0284C7' : '#38BDF8';

      // Prigogine
      const xF = [], sTraj = [];
      for (let x = 0.1; x <= 4.0; x += 0.04) {{
        xF.push(x);
        sTraj.push(0.35 + 0.08 * Math.pow(x - 1.8, 2));
      }}
      Plotly.react('plot-info-ent', [
        {{ x: xF, y: sTraj, type: 'scatter', mode: 'lines', line: {{ color: lineCol, width: 3 }}, name: 'Producción Entrópica σ' }},
        {{ x: [1.8], y: [0.35], type: 'scatter', mode: 'markers', marker: {{ size: 13, color: '#E11D48' }}, name: 'Mínimo de Prigogine' }}
      ], getPlotlyLayout('Fuerza Termodinámica Generalizada (X)', 'Disipación Entrópica σ (mW/K·m³)'), {{ responsive: true }});

      // Transfer Entropy Heatmap
      const nodos = ['Suelo', 'Raíz', 'Tallo', 'Hoja', 'Atmósfera'];
      const teZ = [
        [0.00, 0.82, 0.31, 0.12, 0.05],
        [0.18, 0.00, 0.94, 0.45, 0.08],
        [0.09, 0.22, 0.00, 0.88, 0.14],
        [0.04, 0.11, 0.35, 0.00, 0.92],
        [0.02, 0.05, 0.18, 0.42, 0.00]
      ];
      Plotly.react('plot-info-te', [{{
        z: teZ, x: nodos, y: nodos, type: 'heatmap',
        colorscale: isLight ? [[0, '#FFFFFF'], [0.5, '#93C5FD'], [1, '#0284C7']] : [[0, '#060B14'], [0.5, '#0369A1'], [1, '#38BDF8']]
      }}], getPlotlyLayout('Nodo Destino (Y)', 'Nodo Fuente (X)'), {{ responsive: true }});

      // Friston Contour
      const gx = [], gy = [], gz = [];
      for (let i = 0; i < 40; i++) {{
        const v = -3 + i * (6 / 39);
        gx.push(v); gy.push(v);
      }}
      for (let j = 0; j < 40; j++) {{
        const row = [];
        for (let i = 0; i < 40; i++) {{
          const d = Math.sqrt(gx[i]*gx[i] + gy[j]*gy[j]);
          row.push(Math.exp(-d/2.2) * Math.cos(3 * d) * Math.sin(gx[i]));
        }}
        gz.push(row);
      }}
      Plotly.react('plot-info-f', [{{
        z: gz, x: gx, y: gy, type: 'contour', showscale: false,
        colorscale: isLight ? [[0, '#F8FAFC'], [0.35, '#BAE6FD'], [0.7, '#0284C7'], [1, '#0F172A']] : [[0, '#04070D'], [0.35, '#0C4A6E'], [0.7, '#0284C7'], [1, '#F8FAFC']]
      }}], getPlotlyLayout('Coordenada Espacial X', 'Coordenada Espacial Y'), {{ responsive: true }});
    }}

    __LATENT_SCRIPTS_JS__
    __STATS_SCRIPTS_JS__

    window.addEventListener('DOMContentLoaded', () => {{
      renderDetail(0);
      loadSimulators();
      updateOptica();
      renderBioCharts();
      renderInfoCharts();
      initLatentDashboard();
      renderStatsCharts();
      applyHashRoute();
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{ left: '$$', right: '$$', display: true }},
            {{ left: '\\\\(', right: '\\\\)', display: false }}
          ],
          throwOnError: false
        }});
      }}
    }});
  </script>
</body>
</html>
"""

eras_js = json.dumps(HISTORICAL_ERAS, ensure_ascii=False).replace("</script>", "<\\/script>")
milestones_js = json.dumps(HISTORICAL_MILESTONES, ensure_ascii=False).replace("</script>", "<\\/script>")
sims_js = json.dumps(SIMS, ensure_ascii=False).replace("</script>", "<\\/script>")
latent_html, latent_js = get_latent_dynamics_assets()
stats_html, stats_js = get_statistics_methods_assets()

index_html = (
    index_html.replace("{{", "{")
    .replace("}}", "}")
    .replace("__ERAS_JSON__", eras_js)
    .replace("__MILESTONES_JSON__", milestones_js)
    .replace("__SIMS_JSON__", sims_js)
    .replace("__LATENT_SECTION_HTML__", latent_html)
    .replace("__LATENT_SCRIPTS_JS__", latent_js)
    .replace("__STATS_SECTION_HTML__", stats_html)
    .replace("__STATS_SCRIPTS_JS__", stats_js)
)
Path("index.html").write_text(index_html, encoding="utf-8")
Path(".nojekyll").write_text("", encoding="utf-8")
print("Generated index.html and .nojekyll successfully:", len(index_html), "bytes")
