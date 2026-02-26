import streamlit as st
import pandas as pd
import time

# =====================================================
# PAGE CONFIGURATION
# =====================================================
st.set_page_config(
    page_title="Nexus Sheets AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# OVERRIDE NATIVE CSS & INJECT CUSTOM THEME
# =====================================================
st.markdown("""
<style>
/* Import Premium Web Fonts */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

/* Global Reset & Typography */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    background-color: #030712 !important; /* Deep space black */
    color: #e2e8f0;
}

h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', sans-serif !important;
}

/* Background Gradients & Mesh */
.stApp {
    background: radial-gradient(circle at 15% 50%, rgba(79, 70, 229, 0.08), transparent 25%),
                radial-gradient(circle at 85% 30%, rgba(236, 72, 153, 0.08), transparent 25%);
    background-color: #030712;
}

/* Hide Default Streamlit Elements */
header[data-testid="stHeader"] {display: none;}
footer {display: none;}
#MainMenu {display: none;}
.block-container {
    padding-top: 3rem !important;
    padding-bottom: 3rem !important;
    max-width: 1400px;
}

/* HERO SECTION CSS */
.hero-wrapper {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 6rem 1rem 4rem 1rem;
    text-align: center;
    animation: slideDown 1s cubic-bezier(0.16, 1, 0.3, 1);
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 16px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 999px;
    font-size: 0.875rem;
    font-weight: 500;
    color: #a8b2d1;
    margin-bottom: 2rem;
    backdrop-filter: blur(10px);
}

.hero-badge span {
    color: #4ade80;
    margin-right: 8px;
    animation: pulse 2s infinite;
}

.title-main {
    font-size: clamp(3rem, 8vw, 5.5rem) !important;
    font-weight: 700;
    line-height: 1.1;
    margin-bottom: 1.5rem;
    color: #ffffff;
    letter-spacing: -0.03em;
}

.text-gradient {
    background: linear-gradient(135deg, #818cf8 0%, #c084fc 50%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.subtitle-main {
    font-size: clamp(1rem, 2vw, 1.25rem);
    color: #94a3b8;
    max-width: 650px;
    margin: 0 auto;
    font-weight: 400;
    line-height: 1.6;
}

/* GLASSMORPHISM CARDS */
.glass-panel {
    background: rgba(17, 24, 39, 0.6);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 24px;
    padding: 2.5rem;
    box-shadow: 0 4px 60px rgba(0, 0, 0, 0.4);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.glass-panel:hover {
    border-color: rgba(129, 140, 248, 0.3);
    box-shadow: 0 10px 80px rgba(129, 140, 248, 0.15);
    transform: translateY(-4px);
}

.feature-box {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 20px;
    padding: 2rem;
    height: 100%;
    transition: all 0.3s ease;
}

.feature-box:hover {
    background: rgba(255, 255, 255, 0.04);
    border-color: rgba(255, 255, 255, 0.1);
}

.feature-icon {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, rgba(129, 140, 248, 0.2) 0%, rgba(192, 132, 252, 0.2) 100%);
    border-radius: 14px;
    font-size: 1.5rem;
    margin-bottom: 1.5rem;
    border: 1px solid rgba(129, 140, 248, 0.3);
}

/* CUSTOM STREAMLIT INPUTS */
div[data-baseweb="input"] > div {
    background-color: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 16px !important;
    color: white !important;
    padding: 4px 8px !important;
    transition: all 0.3s ease;
}

div[data-baseweb="input"] > div:hover, 
div[data-baseweb="input"] > div:focus-within {
    border-color: #818cf8 !important;
    box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.2) !important;
}

/* BUTTONS */
button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    padding: 0.75rem 2rem !important;
    border-radius: 16px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(99, 102, 241, 0.3) !important;
}

button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(99, 102, 241, 0.5) !important;
}

button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: white !important;
    border-radius: 16px !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s ease !important;
}

button[kind="secondary"]:hover {
    background: rgba(255, 255, 255, 0.1) !important;
    border-color: rgba(255, 255, 255, 0.2) !important;
}

/* TABS */
button[data-baseweb="tab"] {
    background: transparent !important;
    color: #94a3b8 !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 500 !important;
    font-size: 1rem !important;
    border: none !important;
    padding-bottom: 1rem !important;
    margin-right: 2rem !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: white !important;
    border-bottom: 2px solid #818cf8 !important;
}

div[data-baseweb="tab-highlight"] {
    display: none !important;
}

/* CHAT INTERFACE & DATAFRAME */
.stChatMessage {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    border-radius: 16px !important;
    padding: 1rem !important;
}

[data-testid="stDataFrame"] {
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

/* ANIMATIONS */
@keyframes slideDown {
    from { opacity: 0; transform: translateY(-30px) scale(0.98); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes pulse {
    0% { opacity: 0.4; }
    50% { opacity: 1; text-shadow: 0 0 10px #4ade80;}
    100% { opacity: 0.4; }
}

.fade-in-up {
    animation: fadeInUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    opacity: 0;
}

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# STATE MANAGEMENT
# =====================================================
if "page" not in st.session_state:
    st.session_state.page = "Landing"
if "spreadsheet_id" not in st.session_state:
    st.session_state.spreadsheet_id = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# =====================================================
# PAGE: LANDING
# =====================================================
if st.session_state.page == "Landing":
    st.markdown("""
        <div class="hero-wrapper">
            <div class="hero-badge"><span>●</span> System V2.4 Online Operations</div>
            <h1 class="title-main">Nexus Sheets <span class="text-gradient">AI</span></h1>
            <p class="subtitle-main">Revolutionize enterprise data management. A seamless intelligence bridge between your Google Sheets and autonomous AI pipelines.</p>
        </div>
    """, unsafe_allow_html=True)

    # Input Section
    colA, colB, colC = st.columns([1, 2, 1])
    with colB:
        st.markdown('<div class="glass-panel fade-in-up" style="animation-delay: 0.2s;">', unsafe_allow_html=True)
        st.markdown('<h3 style="text-align: center; margin-bottom: 1.5rem; color: #f8fafc;">Establish Secure Link</h3>', unsafe_allow_html=True)
        
        target_id = st.text_input("Target Spreadsheet ID", placeholder="Enter full Google Sheet ID...", label_visibility="collapsed")
        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
        
        if st.button("Initialize Encrypted Pipeline ⚡", type="primary", use_container_width=True):
            if target_id.strip():
                st.session_state.spreadsheet_id = target_id.strip()
                st.session_state.page = "Workspace"
                st.rerun()
            else:
                st.error("⚠️ Access Denied: Valid Spreadsheet ID required.")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height: 5rem;'></div>", unsafe_allow_html=True)

    # Features Section
    f1, f2, f3 = st.columns(3, gap="large")
    with f1:
        st.markdown("""
            <div class="feature-box fade-in-up" style="animation-delay: 0.3s;">
                <div class="feature-icon">🚀</div>
                <h4 style="color: white; margin-bottom: 0.75rem;">FastAPI Architecture</h4>
                <p style="color: #94a3b8; font-size: 0.95rem; line-height: 1.6;">Ultra-low latency connection bypassing traditional API limits for real-time reads & writes.</p>
            </div>
        """, unsafe_allow_html=True)
    with f2:
        st.markdown("""
            <div class="feature-box fade-in-up" style="animation-delay: 0.4s;">
                <div class="feature-icon">🧠</div>
                <h4 style="color: white; margin-bottom: 0.75rem;">Neural Execution</h4>
                <p style="color: #94a3b8; font-size: 0.95rem; line-height: 1.6;">Embedded Ollama models dynamically interpret human commands into targeted cell mutations.</p>
            </div>
        """, unsafe_allow_html=True)
    with f3:
        st.markdown("""
            <div class="feature-box fade-in-up" style="animation-delay: 0.5s;">
                <div class="feature-icon">🔐</div>
                <h4 style="color: white; margin-bottom: 0.75rem;">Enterprise Grade</h4>
                <p style="color: #94a3b8; font-size: 0.95rem; line-height: 1.6;">Full CRUD operational oversight with strict rollback capacities and zero data retention.</p>
            </div>
        """, unsafe_allow_html=True)

# =====================================================
# PAGE: WORKSPACE
# =====================================================
elif st.session_state.page == "Workspace":
    # Header area
    head1, head2, head3 = st.columns([1, 4, 1])
    with head1:
        if st.button("← Terminate Link", type="secondary"):
            st.session_state.page = "Landing"
            st.session_state.spreadsheet_id = ""
            st.rerun()
    with head2:
        st.markdown(f"""
            <div style="text-align: center;">
                <h2 style="margin-bottom: 0; color: white;">Central Command</h2>
                <p style="color: #818cf8; font-family: monospace; font-size: 0.9rem; background: rgba(129, 140, 248, 0.1); padding: 4px 12px; border-radius: 999px; display: inline-block;">
                    TARGET: {st.session_state.spreadsheet_id[:16]}...
                </p>
            </div>
        """, unsafe_allow_html=True)
    with head3:
        st.markdown("""
            <div style="display: flex; justify-content: flex-end; align-items: center; height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; background: rgba(74, 222, 128, 0.1); border: 1px solid rgba(74, 222, 128, 0.2); padding: 8px 16px; border-radius: 999px; color: #4ade80; font-size: 0.85rem; font-weight: 500;">
                    <div style="width:8px; height:8px; background:#4ade80; border-radius:50%; box-shadow:0 0 10px #4ade80; animation: pulse 2s infinite;"></div>
                    SYNC ACTIVE
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin: 2rem 0;'>", unsafe_allow_html=True)

    # Main Grid
    main_view, assist_view = st.columns([1.6, 1], gap="large")

    with main_view:
        st.markdown('<h3 style="color: white; margin-bottom: 1.5rem;"><span style="color:#818cf8">⊞</span> Data Operations Grid</h3>', unsafe_allow_html=True)
        
        t_view, t_mutate, t_danger = st.tabs(["Data Interface", "Manual Mutate", "Danger Zone"])
        
        with t_view:
            st.markdown("<p style='color: #94a3b8; margin-top: 1rem;'>Snapshot of currently synchronized payload.</p>", unsafe_allow_html=True)
            if st.button("🔄 Force Remote Sync", use_container_width=True):
                st.toast("Triggered FASTAPI Sync Endpoint!")
            # Sample placeholder data
            df = pd.DataFrame({
                "Execution Time": ["10:45:02", "10:48:11", "10:51:59"],
                "Actor": ["User Alpha", "Nexus Script", "User Alpha"],
                "Action": ["Write Cell A1", "Batch Format", "Delete Row 5"],
                "Status": ["✅ SUCCESS", "✅ SUCCESS", "🔄 PENDING"]
            })
            st.dataframe(df, use_container_width=True, hide_index=True)
            
        with t_mutate:
            with st.form("manual_write", clear_on_submit=True):
                st.markdown("<p style='color: #94a3b8; margin-top: 1rem;'>Inject payload to specific coordinates.</p>", unsafe_allow_html=True)
                col_coord, col_val = st.columns(2)
                tgt_cell = col_coord.text_input("Cell Coordinate", placeholder="e.g. B2")
                tgt_val = col_val.text_input("Injection Value", placeholder="Enter data...")
                
                if st.form_submit_button("Commit Payload ⚡", use_container_width=True):
                    if tgt_cell and tgt_val:
                        st.success(f"Payload '{tgt_val}' securely routed to {tgt_cell}.")
                    else:
                        st.error("Invalid parameters.")

        with t_danger:
            st.error("DESTRUCTIVE OPERATIONS OVERRIDE")
            st.markdown("<p style='color: #94a3b8;'>Warning: Actions performed here bypass standard retention logs.</p>", unsafe_allow_html=True)
            d1, d2 = st.columns(2)
            row_idx = d1.number_input("Target Row Index", min_value=1, step=1)
            if d2.button("Purge Row Data", type="primary"):
                st.warning(f"Row {row_idx} execution purge sent.")

    with assist_view:
        st.markdown('<div class="glass-panel" style="padding: 1.5rem; height: 600px; display: flex; flex-direction: column;">', unsafe_allow_html=True)
        st.markdown('<h3 style="color: white; margin-bottom: 1rem; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 1rem;"><span style="color:#f472b6">🤖</span> Nexus Co-Pilot</h3>', unsafe_allow_html=True)
        
        chat_box = st.container(height=400, border=False)
        
        if not st.session_state.chat_history:
            chat_box.markdown("""
                <div style="text-align: center; color: #64748b; margin-top: 40%;">
                    <div style="font-size: 3rem; margin-bottom: 1rem;">✨</div>
                    <p style="font-weight: 500; font-size: 1.1rem; color: #94a3b8;">Awaiting Directives</p>
                    <p style="font-size: 0.9rem;">"Highlight empty cells" or "Summarize Column C"</p>
                </div>
            """, unsafe_allow_html=True)
            
        for msg in st.session_state.chat_history:
            is_user = msg["role"] == "user"
            with chat_box.chat_message(msg["role"], avatar="👤" if is_user else "🤖"):
                color = "#ffffff" if is_user else "#a8c7fa"
                st.markdown(f"<span style='color: {color};'>{msg['content']}</span>", unsafe_allow_html=True)
                
        if cmd := st.chat_input("Input neural command..."):
            st.session_state.chat_history.append({"role": "user", "content": cmd})
            st.rerun()
            
        # Process bot reply
        if st.session_state.chat_history and st.session_state.chat_history[-1]["role"] == "user":
            with chat_box.chat_message("assistant", avatar="🤖"):
                with st.spinner("Analyzing neural pathways..."):
                    time.sleep(1.2)
                    reply = f"Directive acknowledged. Executing analysis on command: '{st.session_state.chat_history[-1]['content']}'."
                    st.markdown(f"<span style='color: #a8c7fa;'>{reply}</span>", unsafe_allow_html=True)
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                    st.rerun()
                    
        st.markdown('</div>', unsafe_allow_html=True)