import streamlit as st


def render_landing_page() -> bool:
    if st.session_state.get("show_login") or (
        st.session_state.get("authenticated") and st.session_state.get("username")
    ):
        return True

    st.markdown(
        """
        <style>
        .stApp {
            background-color: #080C14;
            background-image:
                linear-gradient(rgba(125, 162, 217, 0.035) 1px, transparent 1px),
                linear-gradient(90deg, rgba(125, 162, 217, 0.035) 1px, transparent 1px),
                radial-gradient(circle at 50% 15%, rgba(28, 49, 86, 0.55), transparent 50%),
                radial-gradient(circle at 80% 55%, rgba(245, 185, 66, 0.06), transparent 40%);
            background-size: 48px 48px, 48px 48px, 100% 100%, 100% 100%;
            color: #F8FAFC;
        }

        [data-testid="stSidebar"] {
            display: none;
        }

        .block-container {
            max-width: 1080px !important;
            padding: 0.75rem 2rem 2.5rem !important;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
            height: 2.2rem !important;
        }

        .lp-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.25rem 0 1.1rem;
            border-bottom: 1px solid rgba(30, 41, 59, 0.65);
            margin-bottom: 1.75rem;
        }

        .lp-nav-brand {
            font-weight: 700;
            font-size: 0.92rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #E2E8F0;
        }

        .lp-nav-links {
            display: flex;
            gap: 1.75rem;
            font-size: 0.8rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #94A3B8;
        }

        .lp-hero {
            text-align: center;
            padding: 0.25rem 0 1.25rem;
        }

        .lp-eyebrow {
            display: inline-block;
            padding: 0.28rem 0.85rem;
            border-radius: 999px;
            border: 1px solid rgba(125, 162, 217, 0.3);
            background: rgba(16, 23, 39, 0.8);
            color: #7DA2D9;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            margin-bottom: 0.9rem;
        }

        .lp-title {
            font-size: clamp(2.4rem, 5.2vw, 4.1rem);
            font-weight: 800;
            line-height: 1.03;
            letter-spacing: -0.03em;
            margin: 0 auto 0.95rem;
            max-width: 760px;
            color: #F8FAFC;
        }

        .lp-title .blue {
            color: #7DA2D9;
        }

        .lp-title .gold {
            color: #F5B942;
        }

        .lp-subtitle {
            color: #94A3B8;
            font-size: 0.98rem;
            line-height: 1.55;
            max-width: 540px;
            margin: 0 auto 0.9rem;
        }

        .lp-stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1rem;
            max-width: 640px;
            margin: 1.5rem auto 2.5rem;
            padding: 1rem 1.5rem;
            background: rgba(16, 23, 39, 0.78);
            border: 1px solid #1E293B;
            border-radius: 14px;
            text-align: center;
        }

        .lp-stat-val {
            font-size: 1.5rem;
            font-weight: 700;
            color: #F8FAFC;
        }

        .lp-stat-lbl {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #64748B;
            margin-top: 0.15rem;
        }

        .lp-section-head {
            text-align: center;
            margin: 2.25rem 0 1.25rem;
        }

        .lp-section-eyebrow {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            color: #64748B;
            margin-bottom: 0.4rem;
        }

        .lp-section-title {
            font-size: clamp(1.75rem, 3.2vw, 2.5rem);
            font-weight: 700;
            color: #F8FAFC;
            letter-spacing: -0.02em;
            margin: 0;
        }

        .lp-section-title .gold {
            color: #F5B942;
        }

        .lp-section-title .blue {
            color: #7DA2D9;
        }

        .lp-ex-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 0.85rem;
            margin-bottom: 1.75rem;
            align-items: stretch;
        }

        .lp-ex-card {
            background: linear-gradient(180deg, #101727 0%, #0C1220 100%);
            border: 1px solid #1E293B;
            border-radius: 12px;
            padding: 1.1rem 0.85rem;
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
            min-height: 112px;
        }

        .lp-ex-num {
            color: #F5B942;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            margin-bottom: 0.45rem;
        }

        .lp-ex-name {
            color: #F8FAFC;
            font-size: 0.92rem;
            font-weight: 600;
            margin-bottom: 0.3rem;
        }

        .lp-ex-desc {
            color: #64748B;
            font-size: 0.76rem;
            line-height: 1.4;
        }

        .lp-feat-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 0.85rem;
            margin: 1.25rem 0 2.25rem;
            align-items: stretch;
        }

        .lp-feat-card {
            background: #101727;
            border: 1px solid #1E293B;
            border-radius: 12px;
            padding: 1.15rem 1rem;
            height: 100%;
        }

        .lp-feat-icon {
            color: #F5B942;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            margin-bottom: 0.45rem;
        }

        .lp-feat-title {
            color: #F8FAFC;
            font-size: 0.95rem;
            font-weight: 600;
            margin-bottom: 0.25rem;
        }

        .lp-feat-desc {
            color: #94A3B8;
            font-size: 0.8rem;
            line-height: 1.45;
        }

        .lp-footer {
            text-align: center;
            padding: 3rem 1rem 1rem;
            border-top: 1px solid rgba(30, 41, 59, 0.7);
            margin-top: 2rem;
        }

        .lp-footer-title {
            font-size: clamp(1.6rem, 3vw, 2.25rem);
            font-weight: 700;
            color: #F8FAFC;
            margin-bottom: 0.4rem;
        }

        .lp-footer-title span {
            color: #7DA2D9;
        }

        .lp-footer-sub {
            color: #64748B;
            font-size: 0.86rem;
        }

        @media (max-width: 960px) {
            .lp-ex-grid { grid-template-columns: repeat(3, 1fr); }
            .lp-feat-grid { grid-template-columns: repeat(2, 1fr); }
        }

        @media (max-width: 600px) {
            .lp-ex-grid { grid-template-columns: repeat(2, 1fr); }
            .lp-feat-grid { grid-template-columns: 1fr; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="lp-nav">
            <div class="lp-nav-brand">AI GYM TRAINER</div>
            <div class="lp-nav-links">
                <span>Exercises</span>
                <span>Live Tracking</span>
                <span>Voice Coach</span>
            </div>
        </div>

        <div class="lp-hero">
            <div class="lp-eyebrow">Computer Vision • Pose Estimation</div>
            <h1 class="lp-title">
                REAL-TIME<br>
                <span class="blue">AI GYM</span> <span class="gold">COACH</span>
            </h1>
            <p class="lp-subtitle">
                Automated repetition counting, joint-angle form analysis, and real-time
                AI voice feedback powered by MediaPipe Pose Landmarker and your webcam.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, btn_col, _ = st.columns([1.6, 1, 1.6])
    with btn_col:
        if st.button("Start Session  →", key="landing_start_btn", width="stretch"):
            st.session_state["show_login"] = True
            st.rerun()

    st.markdown(
        """
        <div class="lp-stats">
            <div>
                <div class="lp-stat-val">33</div>
                <div class="lp-stat-lbl">Body Landmarks</div>
            </div>
            <div>
                <div class="lp-stat-val">5</div>
                <div class="lp-stat-lbl">Exercises</div>
            </div>
            <div>
                <div class="lp-stat-val">Live</div>
                <div class="lp-stat-lbl">Form Feedback</div>
            </div>
        </div>

        <div class="lp-section-head">
            <div class="lp-section-eyebrow">Supported Workouts</div>
            <h2 class="lp-section-title">Built for <span class="gold">real athletes</span></h2>
        </div>

        <div class="lp-ex-grid">
            <div class="lp-ex-card">
                <div class="lp-ex-num">01</div>
                <div class="lp-ex-name">Squats</div>
                <div class="lp-ex-desc">Knee &amp; back angle depth checks</div>
            </div>
            <div class="lp-ex-card">
                <div class="lp-ex-num">02</div>
                <div class="lp-ex-name">Push-ups</div>
                <div class="lp-ex-desc">Elbow angle &amp; hip alignment</div>
            </div>
            <div class="lp-ex-card">
                <div class="lp-ex-num">03</div>
                <div class="lp-ex-name">Biceps Curls</div>
                <div class="lp-ex-desc">Shoulder drift &amp; swing control</div>
            </div>
            <div class="lp-ex-card">
                <div class="lp-ex-num">04</div>
                <div class="lp-ex-name">Shoulder Press</div>
                <div class="lp-ex-desc">Full extension &amp; back arch</div>
            </div>
            <div class="lp-ex-card">
                <div class="lp-ex-num">05</div>
                <div class="lp-ex-name">Lunges</div>
                <div class="lp-ex-desc">Front knee &amp; torso balance</div>
            </div>
        </div>

        <div class="lp-section-head">
            <div class="lp-section-eyebrow">How It Works</div>
            <h2 class="lp-section-title">See it in <span class="blue">action</span></h2>
        </div>

        <div class="lp-feat-grid">
            <div class="lp-feat-card">
                <div class="lp-feat-icon">01 • VISION</div>
                <div class="lp-feat-title">Pose Detection</div>
                <div class="lp-feat-desc">Tracks 33 body landmarks in real time using MediaPipe in VIDEO mode.</div>
            </div>
            <div class="lp-feat-card">
                <div class="lp-feat-icon">02 • FORM</div>
                <div class="lp-feat-title">Angle Feedback</div>
                <div class="lp-feat-desc">Computes joint angles every frame to flag posture and depth issues.</div>
            </div>
            <div class="lp-feat-card">
                <div class="lp-feat-icon">03 • TRACKING</div>
                <div class="lp-feat-title">Rep Counter</div>
                <div class="lp-feat-desc">Two-stage state machine counts clean reps with visibility gating.</div>
            </div>
            <div class="lp-feat-card">
                <div class="lp-feat-icon">04 • COACHING</div>
                <div class="lp-feat-title">Works in Real-Time</div>
                <div class="lp-feat-desc">Saves workout history to SQLite with optional Groq voice cues.</div>
            </div>
        </div>

        <div class="lp-footer">
            <div class="lp-footer-title">Built by a human. <span>Backed by data.</span></div>
            <div class="lp-footer-sub">AI Real-time GYM Coach • Computer Vision &amp; Pose Estimation</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    return False
