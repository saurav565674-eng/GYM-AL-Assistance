import streamlit as st
from services.persistence.exercise_repository import authenticate_user


def render_login_wall():
    if st.session_state.get("authenticated") and st.session_state.get("username"):
        return True

    st.markdown(
        """
        <style>
        .stApp {
            background-color: #080C14;
            background-image:
                linear-gradient(rgba(125, 162, 217, 0.04) 1px, transparent 1px),
                linear-gradient(90deg, rgba(125, 162, 217, 0.04) 1px, transparent 1px),
                radial-gradient(circle at 50% 42%, rgba(28, 49, 86, 0.45), transparent 55%);
            background-size: 44px 44px, 44px 44px, 100% 100%;
            color: #F8FAFC;
        }

        [data-testid="stSidebar"] {
            display: none;
        }

        .block-container {
            max-width: 920px !important;
            padding-top: 4.5rem !important;
        }

        .login-top-brand {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            color: #E2E8F0;
            font-weight: 700;
            font-size: 0.95rem;
            letter-spacing: 0.02em;
            margin-bottom: 2.2rem;
            justify-content: center;
        }

        .login-badge {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: rgba(245, 185, 66, 0.14);
            border: 1px solid rgba(245, 185, 66, 0.4);
            color: #F5B942;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.05rem;
            font-weight: 800;
            margin: 0 auto 1rem;
        }

        .gym-title {
            text-align: center;
            color: #F8FAFC;
            font-size: clamp(22px, 3vw, 30px);
            font-weight: 700;
            letter-spacing: -0.02em;
            margin-bottom: 0.35rem;
        }

        .gym-title span {
            color: #7DA2D9;
        }

        .gym-subtitle {
            text-align: center;
            color: #94A3B8;
            font-size: 0.92rem;
            margin-bottom: 1.25rem;
        }

        div[data-testid="stForm"] {
            background: rgba(16, 23, 39, 0.9) !important;
            border: 1px solid rgba(125, 162, 217, 0.22) !important;
            border-radius: 16px !important;
            padding: 2rem 2rem 1.75rem !important;
            box-shadow: 0 24px 64px rgba(0, 0, 0, 0.55);
            backdrop-filter: blur(12px);
        }

        div[data-baseweb="input"] > div {
            background: #0A101C !important;
            border: 1px solid #1E293B !important;
            border-radius: 9px !important;
            color: #F8FAFC !important;
        }

        div[data-baseweb="input"] > div:focus-within {
            border-color: #F5B942 !important;
            box-shadow: 0 0 0 1px rgba(245, 185, 66, 0.25) !important;
        }

        div.stFormSubmitButton > button {
            background: linear-gradient(135deg, #F5B942 0%, #FACC15 100%) !important;
            color: #080C14 !important;
            border: none !important;
            border-radius: 9px !important;
            font-weight: 700 !important;
            font-size: 0.95rem !important;
            padding: 0.65rem 1rem !important;
            margin-top: 0.5rem;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
            box-shadow: 0 6px 20px rgba(245, 185, 66, 0.25);
        }

        div.stFormSubmitButton > button:hover {
            background: linear-gradient(135deg, #FBBF24 0%, #FDE047 100%) !important;
            color: #080C14 !important;
            transform: translateY(-1px);
            box-shadow: 0 10px 26px rgba(245, 185, 66, 0.35);
        }

        .login-footer {
            text-align: center;
            color: #64748B;
            margin-top: 1.5rem;
            font-size: 0.78rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    _, center, _ = st.columns([1, 2.2, 1])

    with center:
        st.markdown(
            '<div class="login-top-brand">AI COACH • REAL-TIME FITNESS</div>',
            unsafe_allow_html=True,
        )

        with st.form("login_form"):
            st.markdown('<div class="login-badge">AI</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="gym-title">AI Real-time GYM <span>Trainer</span></div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="gym-subtitle">Sign in to start your live pose-tracking session.</div>',
                unsafe_allow_html=True,
            )

            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")

            submit_button = st.form_submit_button("Start Session  →", width="stretch")

        if submit_button:
            if not username.strip():
                st.error("Please enter your username.")
                return False

            if not password.strip():
                st.error("Please enter your password.")
                return False

            user = authenticate_user(username.strip(), password)

            if user is None:
                st.error("Incorrect password for this username.")
                return False

            st.session_state["username"] = user["username"]
            st.session_state["user_id"] = user["id"]
            st.session_state["authenticated"] = True
            st.rerun()

        if st.button("← Back to Project Overview", key="back_to_landing_btn", width="stretch"):
            st.session_state["show_login"] = False
            st.rerun()

        st.markdown(
            '<div class="login-footer">Train Smart • Stay Strong • Be Consistent</div>',
            unsafe_allow_html=True,
        )

    return False
