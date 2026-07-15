import streamlit as st
import re

st.set_page_config(page_title="Password Strength Checker", page_icon="🛡️", layout="centered")

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global */
    .stApp {
        font-family: 'Inter', sans-serif;
    }

    /* Hero banner */
    .hero {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        margin-bottom: 1.5rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.25);
    }
    .hero h1 {
        color: #ffffff;
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
    }
    .hero p {
        color: #a0a0cc;
        font-size: 1rem;
        margin-top: 0;
    }

    /* Strength card */
    .strength-card {
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
        transition: all 0.3s ease;
    }
    .strength-card.weak      { background: linear-gradient(135deg, #3b0a0a, #5c1515); border-left: 5px solid #ff4d4d; }
    .strength-card.fair      { background: linear-gradient(135deg, #3b2a0a, #5c4215); border-left: 5px solid #ffa64d; }
    .strength-card.good      { background: linear-gradient(135deg, #2a3b0a, #425c15); border-left: 5px solid #b3ff4d; }
    .strength-card.excellent { background: linear-gradient(135deg, #0a3b2a, #155c42); border-left: 5px solid #4dffb3; }

    .strength-card h3 {
        font-size: 1.3rem;
        font-weight: 700;
        margin: 0 0 0.4rem 0;
    }
    .strength-card p {
        font-size: 0.92rem;
        margin: 0;
        opacity: 0.85;
    }

    /* Requirements checklist */
    .req-item {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        padding: 0.55rem 0.85rem;
        margin: 0.35rem 0;
        border-radius: 10px;
        font-size: 0.92rem;
        font-weight: 500;
        transition: all 0.25s ease;
    }
    .req-item.pass { background: rgba(77, 255, 179, 0.1); color: #4dffb3; border: 1px solid rgba(77, 255, 179, 0.2); }
    .req-item.fail { background: rgba(255, 77, 77, 0.08); color: #ff6b6b; border: 1px solid rgba(255, 77, 77, 0.15); }
    .req-item .icon { font-size: 1.1rem; flex-shrink: 0; }

    /* Tips box */
    .tips-box {
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 1.2rem 1rem;
        margin-top: 1rem;
    }
    .tips-box h4 { margin: 0 0 0.6rem 0; font-size: 1rem; color: #818cf8; }
    .tips-box li { font-size: 0.88rem; margin: 0.25rem 0; color: #c4c4e0; }

    /* Progress bar track */
    .meter-track {
        background: rgba(255, 255, 255, 0.06);
        border-radius: 12px;
        height: 14px;
        overflow: hidden;
        margin: 1rem 0 0.4rem 0;
    }
    .meter-fill {
        height: 100%;
        border-radius: 12px;
        transition: width 0.5s cubic-bezier(.4,0,.2,1), background 0.5s ease;
    }
    .meter-fill.weak      { width: 25%;  background: linear-gradient(90deg, #ff4d4d, #ff6b6b); }
    .meter-fill.fair      { width: 50%;  background: linear-gradient(90deg, #ff8c00, #ffa64d); }
    .meter-fill.good      { width: 75%;  background: linear-gradient(90deg, #a3cc00, #c8ff00); }
    .meter-fill.excellent { width: 100%; background: linear-gradient(90deg, #00cc88, #4dffb3); }

    .meter-label {
        text-align: right;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .meter-label.weak      { color: #ff6b6b; }
    .meter-label.fair      { color: #ffa64d; }
    .meter-label.good      { color: #b3ff4d; }
    .meter-label.excellent { color: #4dffb3; }

    /* Footer */
    .footer {
        text-align: center;
        margin-top: 2.5rem;
        padding: 1.2rem 0;
        border-top: 1px solid rgba(255,255,255,0.08);
        color: #6b7280;
        font-size: 0.82rem;
    }
    .footer strong { color: #a78bfa; }

    /* Hide Streamlit branding */
    #MainMenu, header, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Hero Banner ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🛡️ Password Strength Meter</h1>
    <p>Build unbreakable passwords — check yours in real time.</p>
</div>
""", unsafe_allow_html=True)


# ── Password Input ───────────────────────────────────────────────────────────
password = st.text_input(
    "Enter your password",
    type="password",
    placeholder="Type your password here…",
    label_visibility="collapsed",
)


# ── Strength Logic ───────────────────────────────────────────────────────────
def evaluate(password: str):
    checks = [
        (len(password) >= 8,                      "At least 8 characters"),
        (bool(re.search(r"[A-Z]", password)),     "Uppercase letter (A-Z)"),
        (bool(re.search(r"[a-z]", password)),     "Lowercase letter (a-z)"),
        (bool(re.search(r"\d", password)),         "Number (0-9)"),
        (bool(re.search(r"[!@#$%^&*]", password)),"Special character (!@#$…)"),
    ]
    score = sum(ok for ok, _ in checks)
    return score, checks


def level(score: int):
    if score <= 1:   return "weak",      "Very Weak",   "This password can be cracked in seconds."
    if score == 2:   return "fair",      "Fair",        "Getting there — but still vulnerable."
    if score == 3:   return "good",      "Strong",      "Solid password. One more step to perfection."
    return                "excellent",   "Excellent",   "Outstanding! This password is virtually unbreakable."


# ── Live Feedback ────────────────────────────────────────────────────────────
if password:
    score, checks = evaluate(password)
    cls, label, desc = level(score)

    # Strength card
    st.markdown(f"""
    <div class="strength-card {cls}">
        <h3>{label}</h3>
        <p>{desc}</p>
    </div>
    """, unsafe_allow_html=True)

    # Meter bar
    st.markdown(f"""
    <div class="meter-track">
        <div class="meter-fill {cls}"></div>
    </div>
    <div class="meter-label {cls}">{score} / 4 requirements met</div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height: 0.6rem'></div>", unsafe_allow_html=True)

    # Requirements checklist
    for ok, text in checks:
        icon = "✅" if ok else "❌"
        status = "pass" if ok else "fail"
        st.markdown(f"""
        <div class="req-item {status}">
            <span class="icon">{icon}</span> {text}
        </div>
        """, unsafe_allow_html=True)

    # Improvement tips
    tips = [text for ok, text in checks if not ok]
    if tips:
        items = "".join(f"<li>{t}</li>" for t in tips)
        st.markdown(f"""
        <div class="tips-box">
            <h4>💡 How to improve</h4>
            <ul>{items}</ul>
        </div>
        """, unsafe_allow_html=True)

elif password == "":
    st.markdown("""
    <div style="text-align:center; padding:2rem 0; color:#6b7280; font-size:0.95rem;">
        Start typing above to see your password strength in real time.
    </div>
    """, unsafe_allow_html=True)


# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with 💜 by <strong>Fatima Noman</strong> &nbsp;·&nbsp; Powered by Streamlit
</div>
""", unsafe_allow_html=True)
