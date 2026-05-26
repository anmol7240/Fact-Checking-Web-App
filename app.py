import streamlit as st
import fitz  # PyMuPDF
from groq import Groq
from tavily import TavilyClient
import json
import re
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="VerifAI · Claim Intelligence",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=JetBrains+Mono:wght@300;400;500&family=Instrument+Serif:ital@0;1&display=swap');

:root {
    --bg:        #09090f;
    --bg-2:      #0e0e18;
    --bg-3:      #13131f;
    --border:    #1e1e2e;
    --border-2:  #2a2a3e;
    --text:      #e2e2f0;
    --muted:     #6b6b8a;
    --dim:       #2d2d42;

    --green:     #00e5a0;
    --green-bg:  rgba(0,229,160,0.06);
    --green-bdr: rgba(0,229,160,0.18);

    --amber:     #ffb340;
    --amber-bg:  rgba(255,179,64,0.06);
    --amber-bdr: rgba(255,179,64,0.18);

    --red:       #ff4d6d;
    --red-bg:    rgba(255,77,109,0.06);
    --red-bdr:   rgba(255,77,109,0.18);

    --accent:    #7c6fff;
    --accent-2:  #00c2ff;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"] {
    background: var(--bg) !important;
    color: var(--text);
    font-family: 'Syne', sans-serif;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
.stDeployButton,
#MainMenu, footer,
[data-testid="stStatusWidget"],
[class*="deployButton"],
[class*="viewerBadge"] {
    display: none !important;
    visibility: hidden !important;
}

::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--dim); border-radius: 2px; }

/* ── GRID BACKGROUND ── */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(var(--border) 1px, transparent 1px),
        linear-gradient(90deg, var(--border) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(ellipse 80% 70% at 50% 0%, black 30%, transparent 80%);
    opacity: 0.35;
    pointer-events: none;
    z-index: 0;
}

/* ── HERO ── */
.hero {
    padding: 5rem 2rem 3.5rem;
    text-align: center;
    position: relative;
}

.hero-glow {
    position: absolute;
    top: -80px; left: 50%;
    transform: translateX(-50%);
    width: 700px; height: 400px;
    background: radial-gradient(ellipse, rgba(124,111,255,0.14) 0%, transparent 65%);
    pointer-events: none;
}

.logo-mark {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 2.5rem;
}

.logo-hex {
    width: 32px; height: 32px;
    background: linear-gradient(135deg, var(--accent), var(--accent-2));
    clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
    position: relative;
}

.logo-hex::after {
    content: '';
    position: absolute;
    inset: 3px;
    background: var(--bg);
    clip-path: polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%);
}

.logo-text {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: var(--muted);
    font-family: 'JetBrains Mono', monospace;
}

.hero-headline {
    font-size: clamp(3.5rem, 9vw, 7.5rem);
    font-weight: 800;
    line-height: 0.9;
    letter-spacing: -3px;
    color: var(--text);
    margin-bottom: 1.5rem;
}

.hero-headline em {
    font-family: 'Instrument Serif', serif;
    font-style: italic;
    font-weight: 400;
    background: linear-gradient(100deg, var(--accent) 0%, var(--accent-2) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
}

.hero-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0;
}

/* ── RULE ── */
.rule {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border-2) 25%, var(--border-2) 75%, transparent);
    margin: 0 0 2.5rem;
}

/* ── LABEL ── */
.lbl {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    color: var(--dim);
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

.lbl::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* ── UPLOAD ZONE ── */
[data-testid="stFileUploader"] {
    background: var(--bg-2) !important;
    border: 1px dashed var(--border-2) !important;
    border-radius: 14px !important;
    padding: 2.5rem !important;
    transition: border-color 0.2s ease, background 0.2s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--accent) !important;
    background: var(--bg-3) !important;
}

[data-testid="stFileUploader"] section {
    background: transparent !important;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small {
    color: var(--muted) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem !important;
}

[data-testid="stFileUploader"] button {
    background: var(--bg-3) !important;
    border: 1px solid var(--border-2) !important;
    color: var(--muted) !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
}

/* ── CTA BUTTON ── */
div.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #1a1730 0%, #0f0f1e 100%);
    color: var(--text);
    border: 1px solid var(--border-2);
    padding: 1rem 2.5rem;
    border-radius: 10px;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.82rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

div.stButton > button::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, var(--accent), var(--accent-2));
    opacity: 0;
    transition: opacity 0.3s ease;
}

div.stButton > button:hover {
    border-color: var(--accent);
    color: #fff;
    box-shadow: 0 0 40px rgba(124,111,255,0.18), 0 0 80px rgba(0,194,255,0.08);
    transform: translateY(-1px);
}

div.stButton > button:hover::before { opacity: 0.08; }
div.stButton > button:active { transform: translateY(0); }

/* ── ALERTS ── */
[data-testid="stAlert"] {
    background: var(--bg-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem !important;
    color: var(--muted) !important;
}

/* ── SPINNER ── */
[data-testid="stSpinner"] > div {
    border-top-color: var(--accent) !important;
}

/* ── STATS STRIP ── */
.stats-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1px;
    background: var(--border);
    border-radius: 14px;
    overflow: hidden;
    margin-bottom: 2.5rem;
    border: 1px solid var(--border);
}

.stat-cell {
    background: var(--bg-2);
    padding: 1.8rem 1.5rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    transition: background 0.2s;
}

.stat-cell:hover { background: var(--bg-3); }

.stat-cell::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 14px 14px 0 0;
}

.stat-cell.total::before { background: linear-gradient(90deg, var(--accent), var(--accent-2)); }
.stat-cell.ok::before    { background: var(--green); }
.stat-cell.warn::before  { background: var(--amber); }
.stat-cell.bad::before   { background: var(--red); }

.stat-num {
    font-size: 3.5rem;
    font-weight: 800;
    line-height: 1;
    letter-spacing: -2px;
    margin-bottom: 0.35rem;
}

.stat-cell.total .stat-num { color: var(--text); }
.stat-cell.ok    .stat-num { color: var(--green); }
.stat-cell.warn  .stat-num { color: var(--amber); }
.stat-cell.bad   .stat-num { color: var(--red); }

.stat-lbl {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted);
}

/* ── SECTION TABS ── */
.tab-bar {
    display: flex;
    gap: 1px;
    background: var(--border);
    border-radius: 10px;
    overflow: hidden;
    margin-bottom: 1.5rem;
}

.tab-item {
    flex: 1;
    padding: 0.75rem;
    text-align: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* ── CLAIM CARD ── */
.claim-card {
    background: var(--bg-2);
    border-radius: 12px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 0.65rem;
    border: 1px solid var(--border);
    position: relative;
    overflow: hidden;
    transition: transform 0.15s ease, border-color 0.15s ease;
}

.claim-card:hover {
    transform: translateX(3px);
}

/* Left rail */
.claim-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
}

.claim-card.v::before { background: var(--green); }
.claim-card.i::before { background: var(--amber); }
.claim-card.f::before { background: var(--red); }

/* Top line */
.claim-card::after {
    content: '';
    position: absolute;
    top: 0; left: 3px; right: 0;
    height: 1px;
    opacity: 0.4;
}

.claim-card.v { border-color: var(--green-bdr); }
.claim-card.v::after { background: var(--green); }

.claim-card.i { border-color: var(--amber-bdr); }
.claim-card.i::after { background: var(--amber); }

.claim-card.f { border-color: var(--red-bdr); }
.claim-card.f::after { background: var(--red); }

/* Background tint */
.claim-card.v { background: linear-gradient(135deg, rgba(0,229,160,0.025) 0%, var(--bg-2) 40%); }
.claim-card.i { background: linear-gradient(135deg, rgba(255,179,64,0.025) 0%, var(--bg-2) 40%); }
.claim-card.f { background: linear-gradient(135deg, rgba(255,77,109,0.025) 0%, var(--bg-2) 40%); }

.card-header {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    margin-bottom: 0.9rem;
}

.pill {
    padding: 0.18rem 0.8rem;
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.pill.v { background: var(--green-bg);  color: var(--green); border: 1px solid var(--green-bdr); }
.pill.i { background: var(--amber-bg);  color: var(--amber); border: 1px solid var(--amber-bdr); }
.pill.f { background: var(--red-bg);    color: var(--red);   border: 1px solid var(--red-bdr); }

.card-idx {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    color: var(--dim);
    margin-left: auto;
}

.claim-quote {
    font-size: 0.9rem;
    font-weight: 500;
    color: #b8b8d0;
    line-height: 1.65;
    padding: 0.75rem 1rem;
    background: rgba(255,255,255,0.018);
    border-radius: 7px;
    border-left: 2px solid var(--dim);
    margin-bottom: 0.85rem;
    font-style: italic;
}

.claim-verdict {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: var(--muted);
    line-height: 1.8;
    display: flex;
    gap: 0.6rem;
    align-items: flex-start;
}

.verdict-arrow {
    flex-shrink: 0;
    margin-top: 0.05rem;
}

/* ── GROUP HEADER ── */
.group-hd {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin: 2rem 0 1rem;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid var(--border);
}

.group-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    flex-shrink: 0;
}

.group-hd.gf .group-dot { background: var(--red); box-shadow: 0 0 8px var(--red); }
.group-hd.gi .group-dot { background: var(--amber); box-shadow: 0 0 8px var(--amber); }
.group-hd.gv .group-dot { background: var(--green); box-shadow: 0 0 8px var(--green); }

.group-title {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    font-family: 'JetBrains Mono', monospace;
}

.group-hd.gf .group-title { color: var(--red); }
.group-hd.gi .group-title { color: var(--amber); }
.group-hd.gv .group-title { color: var(--green); }

.group-count {
    margin-left: auto;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem;
    color: var(--dim);
    background: var(--bg-3);
    border: 1px solid var(--border);
    padding: 0.15rem 0.6rem;
    border-radius: 20px;
}

/* ── PROGRESS BAR ── */
.score-bar-wrap {
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 2rem;
}

.score-bar-label {
    display: flex;
    justify-content: space-between;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    color: var(--muted);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 0.9rem;
}

.score-bar-label span { color: var(--text); font-weight: 600; }

.bar-track {
    height: 5px;
    background: var(--border);
    border-radius: 10px;
    overflow: hidden;
    display: flex;
    gap: 2px;
}

.bar-seg {
    height: 100%;
    border-radius: 3px;
    transition: width 0.5s ease;
}

/* ── FILE SUCCESS ── */
.file-ok {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.75rem 1.1rem;
    background: var(--green-bg);
    border: 1px solid var(--green-bdr);
    border-radius: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: var(--green);
    letter-spacing: 1px;
    margin-top: 0.5rem;
}

/* ── FOOTER ── */
.footer {
    text-align: center;
    padding: 4rem 0 2.5rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.55rem;
    color: var(--dim);
    letter-spacing: 6px;
    text-transform: uppercase;
}

.footer strong {
    background: linear-gradient(100deg, var(--accent), var(--accent-2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

</style>
""", unsafe_allow_html=True)


# ── Helpers ───────────────────────────────────────────────────────────────────

def extract_text_from_pdf(uploaded_file) -> str:
    data = uploaded_file.read()
    doc = fitz.open(stream=data, filetype="pdf")
    return "\n".join(page.get_text() for page in doc)


def analyze_claims(text: str, groq_key: str, tavily_key: str) -> list:
    prompt = f"""You are an expert fact-checker AI. Analyze the following document text and:

1. Extract ALL specific, verifiable claims — focus on:
   - Statistics and numbers (e.g., "X% of users", "revenue of $Y billion")
   - Dates and timelines
   - Named entities with attributed facts
   - Technical/scientific claims
   - Financial figures

2. For EACH claim, verify it using your knowledge and flag if it seems outdated or potentially false.

3. Classify each claim as:
   - "Verified" — claim is accurate and matches known data
   - "Inaccurate" — claim is outdated or partially wrong
   - "False" — claim is clearly incorrect or fabricated

Return a JSON array of objects. Each object must have EXACTLY these keys:
- "claim": the exact claim from the document (string)
- "status": one of "Verified", "Inaccurate", or "False" (string)
- "explanation": brief explanation of your verdict, including the correct fact if wrong (string)

Extract at least 5 claims. Return ONLY valid JSON. No markdown, no preamble.

Example response:
[
  {{"claim": "Example claim", "status": "Verified", "explanation": "This is correct because..."}}
]

Document text:
\"\"\"
{text[:6000]}
\"\"\"
"""
    try:
        if groq_key.startswith("xai-"):
            url = "https://api.x.ai/v1/chat/completions"
            headers = {"Authorization": f"Bearer {groq_key}", "Content-Type": "application/json"}
            data = {
                "model": "grok-3",
                "messages": [
                    {"role": "system", "content": "You are a fact-checking AI. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.1,
                "response_format": {"type": "json_object"}
            }
            response = requests.post(url, headers=headers, json=data)
            response.raise_for_status()
            raw = response.json()["choices"][0]["message"]["content"].strip()
        else:
            client = Groq(api_key=groq_key)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a fact-checking AI. Always respond with valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            raw = response.choices[0].message.content.strip()

        raw = re.sub(r"^```json\s*", "", raw)
        raw = re.sub(r"```$", "", raw)
        raw = re.sub(r"^```\s*", "", raw)
        parsed = json.loads(raw)

        if isinstance(parsed, dict):
            if "claims" in parsed:     claims_data = parsed["claims"]
            elif "results" in parsed:  claims_data = parsed["results"]
            else:
                claims_data = []
                for v in parsed.values():
                    if isinstance(v, list):
                        claims_data = v
                        break
        elif isinstance(parsed, list):
            claims_data = parsed
        else:
            claims_data = []

        return [c for c in claims_data if isinstance(c, dict) and all(k in c for k in ["claim", "status", "explanation"])]

    except Exception as e:
        st.error(f"API Error: {str(e)}")
        return []


# ── API Keys ──────────────────────────────────────────────────────────────────
try:
    groq_key = st.secrets["GROQ_API_KEY"]
except:
    groq_key = os.environ.get("GROQ_API_KEY", "")
    if not groq_key:
        st.error("⚠ Groq API Key missing. Add `GROQ_API_KEY` to Streamlit Secrets or environment.")
        st.stop()

try:
    tavily_key = st.secrets["TAVILY_API_KEY"]
except:
    tavily_key = os.environ.get("TAVILY_API_KEY", "")


# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-glow"></div>
    <div class="logo-mark">
        <div class="logo-hex"></div>
        <div class="logo-text">VerifAI &nbsp;·&nbsp; Claim Intelligence Engine</div>
    </div>
    <div class="hero-headline">Verify.<br><em>Every</em> Claim.</div>
    <div class="hero-sub">Automated · AI-Powered · Real-time</div>
</div>
<div class="rule"></div>
""", unsafe_allow_html=True)

# ── UPLOAD ────────────────────────────────────────────────────────────────────
col_main, col_side = st.columns([2, 1], gap="large")

with col_main:
    st.markdown('<div class="lbl">01 &nbsp; Upload Document</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Drop your PDF here",
        type=["pdf"],
        label_visibility="collapsed",
    )

    if uploaded_file:
        st.markdown(f"""
        <div class="file-ok">
            <span>⬡</span>
            <span>{uploaded_file.name}</span>
            <span style="margin-left:auto;opacity:0.5">{round(uploaded_file.size/1024, 1)} KB</span>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    run = st.button("⬡ &nbsp; Run Claim Analysis")

with col_side:
    st.markdown("""
    <div style="padding: 1.8rem; background: var(--bg-2); border: 1px solid var(--border); border-radius: 14px; margin-top: 0.2rem;">
        <div style="font-family:'JetBrains Mono',monospace; font-size:0.58rem; color:var(--dim); letter-spacing:4px; text-transform:uppercase; margin-bottom:1.2rem;">How it works</div>
        <div style="display:flex; flex-direction:column; gap:1rem;">
            <div style="display:flex; gap:0.8rem; align-items:flex-start;">
                <div style="width:22px;height:22px;border-radius:6px;background:rgba(124,111,255,0.12);border:1px solid rgba(124,111,255,0.2);display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:0.6rem;color:var(--accent);font-family:'JetBrains Mono',monospace;font-weight:700;">1</div>
                <div style="font-size:0.78rem;color:var(--muted);line-height:1.5;">Upload any <strong style="color:var(--text)">PDF document</strong> — reports, articles, whitepapers</div>
            </div>
            <div style="display:flex; gap:0.8rem; align-items:flex-start;">
                <div style="width:22px;height:22px;border-radius:6px;background:rgba(0,194,255,0.1);border:1px solid rgba(0,194,255,0.2);display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:0.6rem;color:var(--accent-2);font-family:'JetBrains Mono',monospace;font-weight:700;">2</div>
                <div style="font-size:0.78rem;color:var(--muted);line-height:1.5;">AI extracts all <strong style="color:var(--text)">verifiable claims</strong> — stats, dates, figures</div>
            </div>
            <div style="display:flex; gap:0.8rem; align-items:flex-start;">
                <div style="width:22px;height:22px;border-radius:6px;background:rgba(0,229,160,0.08);border:1px solid rgba(0,229,160,0.2);display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:0.6rem;color:var(--green);font-family:'JetBrains Mono',monospace;font-weight:700;">3</div>
                <div style="font-size:0.78rem;color:var(--muted);line-height:1.5;">Each claim is <strong style="color:var(--text)">cross-verified</strong> and classified instantly</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── ANALYSIS ──────────────────────────────────────────────────────────────────
if run:
    if not uploaded_file:
        st.error("⚠ Please upload a PDF document first.")
    else:
        with st.spinner("Parsing document structure..."):
            doc_text = extract_text_from_pdf(uploaded_file)

        if len(doc_text.strip()) < 50:
            st.error("⚠ Could not extract readable text. Please use a text-based PDF.")
        else:
            with st.spinner("Running intelligence analysis on claims..."):
                claims = analyze_claims(doc_text, groq_key, tavily_key)

            if claims:
                verified   = [c for c in claims if c.get("status") == "Verified"]
                inaccurate = [c for c in claims if c.get("status") == "Inaccurate"]
                false_     = [c for c in claims if c.get("status") == "False"]
                total      = len(claims)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown('<div class="lbl">02 &nbsp; Intelligence Summary</div>', unsafe_allow_html=True)

                # Stats
                c1, c2, c3, c4 = st.columns(4)
                for col, cls, num, label in [
                    (c1, "total", total,           "Total Claims"),
                    (c2, "ok",    len(verified),   "Verified"),
                    (c3, "warn",  len(inaccurate), "Inaccurate"),
                    (c4, "bad",   len(false_),     "False"),
                ]:
                    with col:
                        st.markdown(f"""<div class="stat-cell {cls}">
                            <div class="stat-num">{num}</div>
                            <div class="stat-lbl">{label}</div>
                        </div>""", unsafe_allow_html=True)

                # Score bar
                st.markdown("<br>", unsafe_allow_html=True)
                v_pct = round(len(verified)   / total * 100) if total else 0
                i_pct = round(len(inaccurate) / total * 100) if total else 0
                f_pct = 100 - v_pct - i_pct

                score_label = "High Credibility" if v_pct >= 70 else "Mixed Credibility" if v_pct >= 40 else "Low Credibility"
                st.markdown(f"""
                <div class="score-bar-wrap">
                    <div class="score-bar-label">
                        <span>Document Credibility Score</span>
                        <span>{v_pct}% verified &nbsp;·&nbsp; {score_label}</span>
                    </div>
                    <div class="bar-track">
                        <div class="bar-seg" style="width:{v_pct}%; background:var(--green);"></div>
                        <div class="bar-seg" style="width:{i_pct}%; background:var(--amber);"></div>
                        <div class="bar-seg" style="width:{f_pct}%; background:var(--red);"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Results
                st.markdown('<div class="lbl">03 &nbsp; Detailed Results</div>', unsafe_allow_html=True)

                groups = [
                    (false_,     "f",  "gf", "False Claims"),
                    (inaccurate, "i",  "gi", "Inaccurate Claims"),
                    (verified,   "v",  "gv", "Verified Claims"),
                ]

                for group_items, card_cls, hd_cls, hd_title in groups:
                    if not group_items:
                        continue

                    icons = {"v": "✓", "i": "~", "f": "✗"}
                    st.markdown(f"""
                    <div class="group-hd {hd_cls}">
                        <div class="group-dot"></div>
                        <div class="group-title">{hd_title}</div>
                        <div class="group-count">{len(group_items)} claims</div>
                    </div>""", unsafe_allow_html=True)

                    for idx, item in enumerate(group_items, 1):
                        label_map = {"v": "Verified", "i": "Inaccurate", "f": "False"}
                        st.markdown(f"""
<div class="claim-card {card_cls}">
    <div class="card-header">
        <span class="pill {card_cls}">{icons[card_cls]}&nbsp; {label_map[card_cls]}</span>
        <span class="card-idx">#{idx:02d}</span>
    </div>
    <div class="claim-quote">{item.get('claim', 'N/A')}</div>
    <div class="claim-verdict">
        <span class="verdict-arrow">→</span>
        <span>{item.get('explanation', 'No explanation provided.')}</span>
    </div>
</div>""", unsafe_allow_html=True)

                    st.markdown("<br>", unsafe_allow_html=True)

            else:
                st.warning("⚠ No valid claims extracted. Try a different PDF with factual content.")

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown('<div class="footer"><strong>VerifAI</strong> &nbsp;·&nbsp; Claim Intelligence Engine &nbsp;·&nbsp; Powered by Groq &amp; Tavily</div>', unsafe_allow_html=True)