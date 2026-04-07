import streamlit as st
from datetime import datetime
from utils.summarizer import summarize_text, extract_text_from_file
from utils.email_generator import generate_email
from utils.task_generator import generate_tasks
from utils.research import conduct_research
from utils.report_generator import generate_report
from config import Config

st.set_page_config(
    page_title="C-TAG AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500;600&display=swap');

.block-container {
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
}

.stDeployButton {display:none;}
footer {visibility:hidden;}

.stApp {
    background: #0d0d0d !important;
}

section[data-testid="stSidebar"] {
    background: #080808 !important;
    border-right: 1px solid rgba(255,255,255,0.08) !important;
}
section[data-testid="stSidebar"] .stRadio > label {
    color: rgba(255,255,255,0.5) !important;
    font-size: 11px !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    font-family: 'DM Sans', sans-serif !important;
}
section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label p {
    color: rgba(255,255,255,0.75) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
}

.stButton > button {
    background: #e83030 !important;
    color: white !important;
    border: none !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    border-radius: 2px !important;
    padding: 10px 24px !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: #c42020 !important;
    border: none !important;
}

.stTextInput input {
    background: #141414 !important;
    color: #f0f0f0 !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 2px !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextArea textarea {
    background: #141414 !important;
    color: #f0f0f0 !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 2px !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stSelectbox > div > div {
    background: #141414 !important;
    color: #f0f0f0 !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 2px !important;
}

.stTextInput > label,
.stTextArea > label,
.stSelectbox > label {
    color: rgba(255,255,255,0.6) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
}

h1, h2, h3 {
    color: #f0f0f0 !important;
    font-family: 'DM Sans', sans-serif !important;
}

.streamlit-expanderHeader {
    background: #141414 !important;
    color: #f0f0f0 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 2px !important;
}
</style>
""", unsafe_allow_html=True)

if 'history' not in st.session_state:
    st.session_state.history = []

def add_to_history(feature, output):
    st.session_state.history.append({
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'feature': feature,
        'output': output
    })

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<div style="display:flex;align-items:center;gap:12px;padding:12px 0 20px;'
        'border-bottom:1px solid rgba(255,255,255,0.08);margin-bottom:20px;">'
        '<svg width="42" height="42" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<polygon points="18,4 30,11 18,18 6,11" fill="#00a8e8"/>'
        '<polygon points="6,11 18,18 18,32 6,25" fill="#e83030"/>'
        '<polygon points="30,11 30,25 18,32 18,18" fill="#a02020"/>'
        '<line x1="18" y1="4" x2="18" y2="18" stroke="rgba(255,255,255,0.2)" stroke-width="0.8"/>'
        '<line x1="6" y1="11" x2="18" y2="18" stroke="rgba(255,255,255,0.2)" stroke-width="0.8"/>'
        '<line x1="30" y1="11" x2="18" y2="18" stroke="rgba(255,255,255,0.2)" stroke-width="0.8"/>'
        '</svg>'
        '<div>'
        '<div style="font-family:\'Bebas Neue\',sans-serif;font-size:28px;letter-spacing:4px;'
        'color:#ffffff;line-height:1;">C-TAG</div>'
        '<div style="font-family:\'DM Sans\',sans-serif;font-size:10px;'
        'color:rgba(255,255,255,0.35);letter-spacing:2px;text-transform:uppercase;'
        'margin-top:2px;">AI Assistant ®</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )

    feature = st.radio(
        "Select a Feature",
        [
            "🏠 Home",
            "📝 Text Summarizer",
            "✉️ Email Generator",
            "✅ Task Generator",
            "🔍 Research Assistant",
            "📄 Report Generator",
            "📜 History"
        ]
    )

# ── HOME ──────────────────────────────────────────────────────────────────────
if feature == "🏠 Home":

    home_html = (
        '<style>'
        '@import url("https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500;600&display=swap");'
        '.hw{background:#0a0a0a;border-radius:6px;overflow:hidden;border:1px solid rgba(255,255,255,0.06);position:relative;}'
        '.htop{padding:52px 52px 0;position:relative;overflow:hidden;}'
        '.htop::before{content:"";position:absolute;top:-100px;right:-80px;width:420px;height:420px;background:radial-gradient(circle,rgba(220,40,40,0.18) 0%,transparent 70%);pointer-events:none;}'
        '.htop::after{content:"";position:absolute;bottom:-60px;left:-40px;width:300px;height:300px;background:radial-gradient(circle,rgba(0,168,232,0.1) 0%,transparent 70%);pointer-events:none;}'
        '.bh{display:flex;align-items:center;gap:16px;margin-bottom:32px;}'
        '.bn{font-family:"Bebas Neue",sans-serif;font-size:32px;letter-spacing:5px;color:#fff;line-height:1;}'
        '.bs{font-family:"DM Sans",sans-serif;font-size:10px;color:rgba(255,255,255,0.35);letter-spacing:2.5px;text-transform:uppercase;margin-top:3px;}'
        '.bdiv{width:1px;height:44px;background:rgba(255,255,255,0.12);margin:0 8px;}'
        '.bdesc{font-family:"DM Sans",sans-serif;font-size:13px;color:rgba(255,255,255,0.38);line-height:1.5;max-width:180px;}'
        '.ey{display:inline-flex;align-items:center;gap:8px;background:rgba(220,40,40,0.12);border:1px solid rgba(220,40,40,0.28);border-radius:2px;padding:5px 14px;font-size:10px;font-weight:500;color:#ff6b6b;letter-spacing:2px;text-transform:uppercase;margin-bottom:18px;font-family:"DM Sans",sans-serif;}'
        '.edot{width:6px;height:6px;border-radius:50%;background:#ff4444;display:inline-block;animation:epulse 2s infinite;}'
        '@keyframes epulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:0.4;transform:scale(0.7)}}'
        '.ht{font-family:"Bebas Neue",sans-serif;font-size:78px;line-height:0.93;color:#fff;letter-spacing:2px;margin-bottom:14px;}'
        '.htr{color:#e83030;}'
        '.htb{color:#00a8e8;}'
        '.hsu{font-family:"DM Sans",sans-serif;font-size:15px;font-weight:300;color:rgba(255,255,255,0.46);max-width:500px;line-height:1.7;margin-bottom:48px;}'
        '.st{display:flex;border-top:1px solid rgba(255,255,255,0.07);}'
        '.si{flex:1;padding:24px 32px;border-right:1px solid rgba(255,255,255,0.07);}'
        '.si:last-child{border-right:none;}'
        '.sn{font-family:"Bebas Neue",sans-serif;font-size:34px;color:#fff;letter-spacing:2px;line-height:1;}'
        '.sn span{color:#e83030;}'
        '.sl{font-family:"DM Sans",sans-serif;font-size:10px;color:rgba(255,255,255,0.3);letter-spacing:1.5px;text-transform:uppercase;margin-top:4px;}'
        '.fg{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(255,255,255,0.06);}'
        '.fc{background:#0e0e0e;padding:28px 26px;border-top:2px solid transparent;}'
        '.fc.r{border-top-color:#e83030;}'
        '.fc.b{border-top-color:#00a8e8;}'
        '.fi{font-size:22px;margin-bottom:12px;}'
        '.fn{font-family:"DM Sans",sans-serif;font-size:14px;font-weight:600;color:#f0f0f0;margin-bottom:7px;}'
        '.fd{font-family:"DM Sans",sans-serif;font-size:12px;font-weight:300;color:rgba(255,255,255,0.38);line-height:1.65;}'
        '.hfoot{display:flex;justify-content:space-between;align-items:center;padding:16px 52px;border-top:1px solid rgba(255,255,255,0.05);}'
        '.hfc{font-family:"DM Sans",sans-serif;font-size:11px;color:rgba(255,255,255,0.18);}'
        '.hfb{font-family:"Bebas Neue",sans-serif;font-size:13px;letter-spacing:3px;color:rgba(255,255,255,0.15);}'
        '</style>'
        '<div class="hw">'
          '<div class="htop">'
            '<div class="bh">'
              '<svg width="50" height="50" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">'
                '<polygon points="18,4 30,11 18,18 6,11" fill="#00a8e8"/>'
                '<polygon points="6,11 18,18 18,32 6,25" fill="#e83030"/>'
                '<polygon points="30,11 30,25 18,32 18,18" fill="#a02020"/>'
                '<line x1="18" y1="4" x2="18" y2="18" stroke="rgba(255,255,255,0.25)" stroke-width="0.8"/>'
                '<line x1="6" y1="11" x2="18" y2="18" stroke="rgba(255,255,255,0.25)" stroke-width="0.8"/>'
                '<line x1="30" y1="11" x2="18" y2="18" stroke="rgba(255,255,255,0.25)" stroke-width="0.8"/>'
              '</svg>'
              '<div>'
                '<div class="bn">C-TAG</div>'
                '<div class="bs">Personal AI Assistant ®</div>'
              '</div>'
              '<div class="bdiv"></div>'
              '<div class="bdesc">Automate your daily tasks with AI</div>'
            '</div>'
            '<div class="ey"><span class="edot"></span> Powered by C-TAG </div>'
            '<div class="ht">STOP DOING<br><span class="htr">REPETITIVE</span><br><span class="htb">TASKS.</span></div>'
            '<p class="hsu">C-TAG AI Assistant automates your daily grind — emails, summaries, reports, research and tasks — so you focus on what actually matters.</p>'
            '<div class="st">'
              '<div class="si"><div class="sn">5<span>+</span></div><div class="sl">AI Tools</div></div>'
              '<div class="si"><div class="sn">10<span>x</span></div><div class="sl">Faster Workflow</div></div>'
              '<div class="si"><div class="sn">0</div><div class="sl">Repetitive Work</div></div>'
              '<div class="si"><div class="sn">24<span>/7</span></div><div class="sl">Available</div></div>'
            '</div>'
          '</div>'
          '<div class="fg">'
            '<div class="fc b"><div class="fi">📝</div><div class="fn">Text Summarizer</div><div class="fd">Condense long docs into crisp summaries. PDF, DOCX and TXT.</div></div>'
            '<div class="fc r"><div class="fi">✉️</div><div class="fn">Email Generator</div><div class="fd">Professional emails in any tone with zero effort.</div></div>'
            '<div class="fc b"><div class="fi">✅</div><div class="fn">Task Generator</div><div class="fd">Turn goals into prioritized task lists instantly.</div></div>'
            '<div class="fc r"><div class="fi">🔍</div><div class="fn">Research Assistant</div><div class="fd">Deep structured research on any topic in seconds.</div></div>'
            '<div class="fc b"><div class="fi">📄</div><div class="fn">Report Generator</div><div class="fd">Polished business or academic reports from raw notes.</div></div>'
            '<div class="fc r"><div class="fi">📜</div><div class="fn">History and Export</div><div class="fd">Every output saved. Download or copy anytime.</div></div>'
          '</div>'
          '<div class="hfoot">'
            '<span class="hfc">© 2026 C-TAG · All rights reserved</span>'
            '<span class="hfb">C-TAG ®</span>'
          '</div>'
        '</div>'
    )
    st.markdown(home_html, unsafe_allow_html=True)


# ── TEXT SUMMARIZER ───────────────────────────────────────────────────────────
elif feature == "📝 Text Summarizer":
    st.markdown("## 📝 Text Summarizer")
    text = st.text_area("Enter text to summarize", height=200)
    length = st.selectbox("Summary Length", ["Brief", "Medium", "Detailed"])
    if st.button("Generate Summary"):
        if text.strip():
            with st.spinner("Generating..."):
                try:
                    summary = summarize_text(text, length)
                    st.text_area("Result", summary, height=260)
                    add_to_history("Summarizer", summary)
                    st.success("Saved to history.")
                except Exception as e:
                    st.error(str(e))
        else:
            st.warning("Please enter some text.")


# ── EMAIL GENERATOR ───────────────────────────────────────────────────────────
elif feature == "✉️ Email Generator":
    st.markdown("## ✉️ Email Generator")
    recipient = st.text_input("Recipient Name / Title")
    purpose   = st.text_input("Email Purpose / Subject")
    points    = st.text_area("Key Points to Include")
    tone      = st.selectbox("Tone", Config.EMAIL_TONES)
    if st.button("Generate Email"):
        if recipient and purpose and points:
            with st.spinner("Generating..."):
                try:
                    email = generate_email(recipient, purpose, points, tone)
                    st.text_area("Generated Email", email, height=320)
                    add_to_history("Email", email)
                    st.success("Saved to history.")
                except Exception as e:
                    st.error(str(e))
        else:
            st.warning("Please fill all fields.")


# ── TASK GENERATOR ────────────────────────────────────────────────────────────
elif feature == "✅ Task Generator":
    st.markdown("## ✅ Task Generator")
    goal      = st.text_input("Your Goal / Project")
    context   = st.text_area("Additional Context (optional)")
    timeframe = st.text_input("Timeframe (e.g. 1 week)")
    if st.button("Generate Tasks"):
        if goal:
            with st.spinner("Generating..."):
                try:
                    tasks = generate_tasks(goal, context, timeframe)
                    st.text_area("Task List", tasks, height=320)
                    add_to_history("Tasks", tasks)
                    st.success("Saved to history.")
                except Exception as e:
                    st.error(str(e))
        else:
            st.warning("Please enter a goal.")


# ── RESEARCH ASSISTANT ────────────────────────────────────────────────────────
elif feature == "🔍 Research Assistant":
    st.markdown("## 🔍 Research Assistant")
    topic = st.text_input("Research Topic")
    focus = st.text_input("Specific Focus Area (optional)")
    depth = st.selectbox("Research Depth", ["basic", "deep"])
    if st.button("Conduct Research"):
        if topic:
            with st.spinner("Researching..."):
                try:
                    research = conduct_research(topic, focus, "", depth)
                    st.markdown(research)
                    add_to_history("Research", research)
                    st.success("Saved to history.")
                except Exception as e:
                    st.error(str(e))
        else:
            st.warning("Please enter a topic.")


# ── REPORT GENERATOR ──────────────────────────────────────────────────────────
elif feature == "📄 Report Generator":
    st.markdown("## 📄 Report Generator")
    title   = st.text_input("Report Title")
    purpose = st.text_input("Report Purpose")
    content = st.text_area("Key Information / Data", height=180)
    rtype   = st.selectbox("Report Type", ["general", "business", "academic"])
    if st.button("Generate Report"):
        if title and purpose and content:
            with st.spinner("Generating..."):
                try:
                    report = generate_report(title, purpose, content, rtype)
                    st.markdown(report)
                    add_to_history("Report", report)
                    st.success("Saved to history.")
                except Exception as e:
                    st.error(str(e))
        else:
            st.warning("Please fill all fields.")


# ── HISTORY ───────────────────────────────────────────────────────────────────
elif feature == "📜 History":
    st.markdown("## 📜 History")
    if not st.session_state.history:
        st.info("No history yet. Generate something first!")
    else:
        for idx, item in enumerate(reversed(st.session_state.history)):
            with st.expander(f"{item['timestamp']} — {item['feature']}"):
                st.text_area("Output", value=item['output'], height=200,
                             disabled=True, key=f"hist_{idx}")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📋 Show to Copy", key=f"copy_{idx}"):
                        st.code(item['output'])
                with col2:
                    st.download_button(
                        "💾 Download",
                        data=item['output'],
                        file_name=f"{item['feature']}.txt",
                        mime="text/plain",
                        key=f"dl_{idx}"
                    )
        if st.button("🗑️ Clear All History"):
            st.session_state.history = []
            st.success("History cleared.")
            st.rerun()