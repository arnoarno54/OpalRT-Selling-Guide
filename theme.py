"""
OPAL-RT brand theme for the Solution Finder.

Everything visual lives here: the palette sampled from opal-rt.com, the
shared image URLs, and the CSS that is injected once at app start. Editing a
single constant (e.g. RED) re-skins the whole app, so keep brand decisions in
this file only.
"""

# --------------------------------------------------------------------------- #
#  Palette  (matches the opal-rt.com red / ink / white identity)
#  If you have the official brand kit, paste the exact Pantone/HEX into RED.
# --------------------------------------------------------------------------- #
RED       = "#E2001A"   # OPAL-RT signature red  (primary)
RED_DARK  = "#B00014"   # hover / pressed
RED_SOFT  = "#FBE5E8"   # tint for subtle fills
INK       = "#15191E"   # near-black headings & dark sections
SLATE     = "#2A323C"   # secondary dark
MUTED     = "#646E7B"   # secondary text
LINE      = "#E4E8ED"   # hairline borders
SURFACE   = "#FFFFFF"   # card / page surface
CANVAS    = "#F4F6F8"   # app background

# --------------------------------------------------------------------------- #
#  Shared imagery  (live OPAL-RT CDN assets, confirmed to exist)
#  These load in the browser. If hotlink protection ever blocks them, drop a
#  local copy into ./assets using the matching ASSET_FILE name (see catalog).
# --------------------------------------------------------------------------- #
BASE = "https://www.opal-rt.com/wp-content/uploads"

LOGO       = f"{BASE}/2025/07/cropped-WYSIWYG-News-OPAL-RT-logo-270x270.png"
HERO       = f"{BASE}/2025/05/Hero-Principal_Partners_1920-x-750.jpeg"
CTA_BANNER = f"{BASE}/2025/05/CTA-Banner_Diagram_1920x718.jpeg"

IMG_ENERGY    = f"{BASE}/2025/05/Text-And-Media-Offset_Energy_2048x2048-1024x1024.jpeg"
IMG_PE        = f"{BASE}/2025/05/Text-And-Media-Offset_Power-Electronics_2048x2048-1024x1024.jpeg"
IMG_AUTO      = f"{BASE}/2025/05/Text-And-Media-Offset_Automotive_2048x2048-1024x1024.jpeg"
IMG_AERO      = f"{BASE}/2025/05/Text-And-Media-Offset_Aerospace_2048x2048-1024x1024.jpeg"
IMG_AUTONOMY  = f"{BASE}/2025/05/Text-And-Media-Offset_Autonomy_2048x2048-1024x1024.jpeg"
IMG_RESEARCH  = f"{BASE}/2025/05/Text-And-Media-Offset_Research_2048x2048-1024x1024.jpeg"

# Confirmed product hero shots
IMG_RT_LAB   = f"{BASE}/2025/04/Hero-Product_RT-LAB.png"
IMG_HYPERSIM = f"{BASE}/2025/04/Hero-Product_HYPERSIM.png"
IMG_OP4605   = f"{BASE}/2025/10/Hero-Product_OP4605XG-Front_1920x1920.png"
IMG_OP4610   = f"{BASE}/2026/01/Hero-Product_OP4610XG2-Front_1920x1920.png"
IMG_OP5707   = f"{BASE}/2025/10/Hero-Product_OP5707XG2-Front-Facing_1920x1920.png"
IMG_VERISTAND = f"{BASE}/2025/12/Content-Card-Logo-and-Image_Software-NI-VeriStand-Add-On-640x400.png"

# External destinations used by the call-to-action buttons
URL_CONTACT  = "https://www.opal-rt.com/contact-us/"
URL_TRAINING = "https://www.opal-rt.com/forms/training-request-form/"
URL_HOME     = "https://www.opal-rt.com/"


def css() -> str:
    """Return the full stylesheet injected once via st.markdown."""
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap');

:root {{
  --red:{RED}; --red-dark:{RED_DARK}; --ink:{INK}; --slate:{SLATE};
  --muted:{MUTED}; --line:{LINE}; --surface:{SURFACE}; --canvas:{CANVAS};
}}

/* ----- app shell ----- */
.stApp {{ background:var(--canvas); }}
html, body, .stApp, [class*="css"] {{ font-family:'Inter',system-ui,sans-serif; color:var(--ink); }}
.block-container {{ max-width:980px; margin-left:auto; margin-right:auto;
  padding-top:1.2rem; padding-bottom:4rem; }}

/* hide default streamlit chrome */
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer {{ display:none !important; }}
[data-testid="stSidebar"] {{ display:none !important; }}
[data-testid="stDecoration"] {{ display:none !important; }}

/* ----- typography ----- */
h1,h2,h3,h4 {{ font-family:'Manrope',sans-serif; color:var(--ink); letter-spacing:-.02em; }}
h1 {{ font-weight:800; font-size:2.05rem; line-height:1.1; }}
h2 {{ font-weight:800; font-size:1.5rem; }}
p, li {{ color:var(--slate); }}

/* ----- branded top bar ----- */
.orh {{
  display:flex; align-items:center; gap:14px; padding:14px 20px; margin:-1.2rem -1rem 0;
  background:var(--surface); border-bottom:1px solid var(--line);
}}
.orh img {{ height:34px; width:auto; }}
.orh .wm {{ font-family:'Manrope'; font-weight:800; font-size:1.05rem; letter-spacing:.02em; color:var(--ink); }}
.orh .wm b {{ color:var(--red); }}
.orh .tag {{ margin-left:auto; font-size:.78rem; font-weight:600; color:var(--muted);
  text-transform:uppercase; letter-spacing:.14em; }}
.rule {{ height:3px; background:var(--red); margin:0 -1rem 0; }}

/* progress + breadcrumb */
.prog-wrap {{ margin:20px 0 6px; }}
.prog-track {{ height:5px; background:var(--line); border-radius:99px; overflow:hidden; }}
.prog-fill {{ height:100%; background:var(--red); border-radius:99px; transition:width .35s ease; }}
.crumbs {{ display:flex; flex-wrap:wrap; gap:6px; margin-top:12px; }}
.crumb {{ font-size:.72rem; font-weight:600; color:var(--slate); background:var(--surface);
  border:1px solid var(--line); padding:4px 10px; border-radius:99px; }}
.crumb .n {{ color:var(--red); margin-right:5px; }}
.step-label {{ font-size:.74rem; font-weight:700; letter-spacing:.16em; text-transform:uppercase;
  color:var(--red); margin-bottom:6px; }}

/* hero strip on question pages */
.qhero {{ position:relative; border-radius:16px; overflow:hidden; margin:14px 0 22px;
  background:var(--ink); min-height:150px; box-shadow:0 14px 34px -22px rgba(0,0,0,.55); }}
.qhero img {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:.42; }}
.qhero .ov {{ position:relative; padding:30px 30px; }}
.qhero h1 {{ color:#fff; }}
.qhero p {{ color:#D7DCE2; font-size:1.02rem; margin:.5rem 0 0; max-width:62ch; }}

/* ----- option cards (bordered containers) ----- */
[data-testid="stVerticalBlockBorderWrapper"] {{
  background:var(--surface); border:1px solid var(--line) !important; border-radius:14px;
  border-left:4px solid var(--red) !important; padding:6px 4px;
  transition:box-shadow .2s ease, transform .2s ease, border-color .2s ease;
}}
[data-testid="stVerticalBlockBorderWrapper"]:hover {{
  box-shadow:0 16px 30px -20px rgba(21,25,30,.45); transform:translateY(-2px);
}}
.opt-title {{ font-family:'Manrope'; font-weight:700; font-size:1.06rem; color:var(--ink); margin:2px 0 4px; }}
.opt-desc  {{ font-size:.9rem; color:var(--muted); line-height:1.45; margin:0; }}

/* ----- buttons ----- */
.stButton > button {{
  border-radius:10px; font-family:'Manrope'; font-weight:700; font-size:.92rem;
  padding:.55rem 1.1rem; border:1px solid transparent; transition:all .18s ease;
}}
.stButton > button[kind="primary"] {{ background:var(--red); color:#fff; }}
.stButton > button[kind="primary"]:hover {{ background:var(--red-dark); transform:translateY(-1px);
  box-shadow:0 10px 20px -12px rgba(176,0,20,.8); }}
.stButton > button[kind="secondary"] {{ background:transparent; color:var(--slate); border:1px solid var(--line); }}
.stButton > button[kind="secondary"]:hover {{ border-color:var(--ink); color:var(--ink); background:#fff; }}

/* link buttons (CTAs) */
.stLinkButton a {{
  border-radius:10px !important; font-family:'Manrope' !important; font-weight:700 !important;
  font-size:.92rem !important; padding:.62rem 1rem !important; transition:all .18s ease !important;
  width:100%; justify-content:center;
}}
.stLinkButton a[kind="primary"], .stLinkButton a[data-testid="stBaseButton-primary"] {{
  background:var(--red) !important; color:#fff !important; border:1px solid var(--red) !important;
}}
.stLinkButton a[kind="primary"]:hover {{ background:var(--red-dark) !important; transform:translateY(-1px); }}
.stLinkButton a[kind="secondary"], .stLinkButton a[data-testid="stBaseButton-secondary"] {{
  background:#fff !important; color:var(--ink) !important; border:1px solid var(--line) !important;
}}
.stLinkButton a[kind="secondary"]:hover {{ border-color:var(--ink) !important; }}

/* ----- result page ----- */
.rec-eyebrow {{ font-family:'Manrope'; font-weight:800; font-size:.76rem; letter-spacing:.18em;
  text-transform:uppercase; color:var(--red); }}
.figure {{ position:relative; border-radius:14px; overflow:hidden; background:
  radial-gradient(120% 120% at 80% 0%, #20262E 0%, var(--ink) 70%);
  aspect-ratio:1/1; display:flex; align-items:center; justify-content:center; }}
.figure::after {{ content:"OPAL-RT"; position:absolute; bottom:10px; right:14px;
  font-family:'Manrope'; font-weight:800; font-size:.7rem; letter-spacing:.12em; color:rgba(255,255,255,.16); }}
.figure img {{ width:100%; height:100%; object-fit:contain; padding:14px; }}
.badge {{ display:inline-block; font-family:'Manrope'; font-weight:700; font-size:.72rem;
  letter-spacing:.04em; color:var(--red); background:var(--red-soft); padding:5px 11px; border-radius:99px; }}
.rec-name {{ font-family:'Manrope'; font-weight:800; font-size:2rem; line-height:1.05; margin:.5rem 0 .35rem; }}
.rec-tag {{ font-size:1.05rem; color:var(--slate); margin:0 0 .4rem; }}
.why {{ background:var(--surface); border:1px solid var(--line); border-left:4px solid var(--red);
  border-radius:12px; padding:16px 18px; margin:6px 0 4px; }}
.why h4 {{ margin:0 0 6px; font-size:.95rem; }}
.why p {{ margin:0; font-size:.92rem; color:var(--slate); }}
.hl {{ font-size:.93rem; color:var(--slate); margin:.18rem 0; padding-left:20px; position:relative; }}
.hl::before {{ content:""; position:absolute; left:2px; top:.55em; width:7px; height:7px;
  background:var(--red); border-radius:2px; }}
.pair-card {{ background:var(--surface); border:1px solid var(--line); border-radius:12px;
  padding:14px 14px; height:100%; }}
.pair-card .k {{ font-family:'Manrope'; font-weight:700; font-size:.95rem; color:var(--ink); }}
.pair-card .c {{ font-size:.72rem; font-weight:600; color:var(--red); text-transform:uppercase;
  letter-spacing:.08em; }}
.pair-card .d {{ font-size:.84rem; color:var(--muted); margin-top:5px; line-height:1.4; }}

/* CTA band */
.cta-band {{ position:relative; border-radius:16px; overflow:hidden; margin:26px 0 8px; background:var(--ink); }}
.cta-band img {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:.30; }}
.cta-band .in {{ position:relative; padding:26px 28px 8px; }}
.cta-band h2 {{ color:#fff; margin:0 0 4px; }}
.cta-band p {{ color:#D7DCE2; margin:0 0 14px; }}

.section-h {{ font-family:'Manrope'; font-weight:800; font-size:1.15rem; margin:24px 0 4px; }}
hr {{ border:none; border-top:1px solid var(--line); margin:18px 0; }}
a {{ color:var(--red); }}

@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{ transition:none !important; animation:none !important; }}
}}
@media (max-width: 640px) {{
  h1 {{ font-size:1.6rem; }} .rec-name {{ font-size:1.55rem; }} .qhero .ov {{ padding:22px; }}
}}
</style>
"""
