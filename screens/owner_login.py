
import streamlit as st

from utils.database import initialize_firebase
from utils.authentication import verify_owner


# ==========================================
# CONFIGURATION
# ==========================================

DEFAULT_OWNER_SHOP_ID = "SHOP001"


# ==========================================
# ADMIN LOGIN PAGE
# ==========================================

def show_owner_login():

    st.markdown("""
        <style>

        [data-testid="stSidebar"] {
            display: none;
        }

        .stApp {
            background: #f4f8f5;
        }

        .block-container {
            max-width: 1050px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .login-header {
            background: linear-gradient(135deg, #064e3b, #15803d);
            padding: 35px 30px;
            border-radius: 18px;
            color: white;
            text-align: center;
            margin-bottom: 28px;
        }

        .login-header h1 {
            color: white;
            font-size: 34px;
            margin-bottom: 8px;
            font-weight: 750;
        }

        .login-header p {
            color: #dcfce7;
            font-size: 15px;
            margin-bottom: 0;
        }

        .login-card {
            background: white;
            border: 1px solid #e2eee5;
            border-radius: 18px;
            padding: 28px;
            box-shadow: 0 5px 22px rgba(0,0,0,0.05);
        }

        .login-card h3 {
            color: #14532d;
            text-align: center;
            font-size: 24px;
            margin-bottom: 5px;
        }

        .login-subtitle {
            color: #64748b;
            text-align: center;
            font-size: 14px;
            margin-bottom: 25px;
        }

        div.stButton > button,
        div.stFormSubmitButton > button {
            background: #15803d;
            color: white;
            border: none;
            border-radius: 9px;
            min-height: 45px;
            font-weight: 650;
        }

        div.stButton > button:hover,
        div.stFormSubmitButton > button:hover {
            background: #166534;
            color: white;
            border: none;
        }

        div[data-testid="stTextInput"] label {
            color: #334155;
            font-weight: 600;
        }

        .security-note {
            background: #f0fdf4;
            border: 1px solid #bbf7d0;
            padding: 13px;
            border-radius: 10px;
            color: #166534;
            font-size: 13px;
            text-align: center;
            margin-top: 20px;
        }

        .footer-text {
            text-align: center;
            color: #94a3b8;
            font-size: 12px;
            margin-top: 28px;
        }

        </style>
    """, unsafe_allow_html=True)

    # ======================================
    # HEADER
    # ======================================

    st.markdown("""
        <div class="login-header">
            <h1>🌾 Smart Ration-BPL</h1>
            <p>Fair Price Shop Management Portal</p>
        </div>
    """, unsafe_allow_html=True)

    # ======================================
    # LOGIN LAYOUT
    # ======================================

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("""
            <div class="login-card">
                <h3>🔐 Admin Login</h3>
                <p class="login-subtitle">
                    Secure Admin Login
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.write("")

        db = initialize_firebase()

        if db is None:
            st.error("Unable to connect to Firebase. Please try again.")
            return

        # ==================================
        # LOGIN FORM
        # ==================================

        with st.form("owner_login_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter your owner username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            st.write("")

            submitted = st.form_submit_button(
                "Login to Dashboard  →",
                use_container_width=True
            )

        # ==================================
        # AUTHENTICATION
        # ==================================

        if submitted:

            if not username.strip() or not password:
                st.error("Please enter username and password.")

            else:

                with st.spinner("Verifying your login..."):

                    result = verify_owner(
                        username.strip(),
                        password,
                        db
                    )

                if not result:
                    st.error("Invalid username or password.")

                else:

                    owner_username = result.get(
                        "username",
                        username.strip()
                    )

                    owner_shop_id = result.get("shop_id")

                    # Initial shopowner account mapping
                    if (
                        owner_username.strip().lower() == "shopowner"
                        and str(owner_shop_id or "").strip().lower()
                        in ["single_shop", "", "none"]
                    ):
                        owner_shop_id = DEFAULT_OWNER_SHOP_ID

                    if not owner_shop_id:
                        st.error(
                            "Shop ID is missing. Contact administrator."
                        )

                    else:

                        owner_shop_id = str(owner_shop_id).strip()

                        st.session_state["owner_logged_in"] = True
                        st.session_state["owner_role"] = result.get("role")
                        st.session_state["owner_username"] = owner_username
                        st.session_state["owner_shop_id"] = owner_shop_id
                        st.session_state["owner_id"] = result.get("owner_id")

                        st.session_state["owner"] = {
                            **result,
                            "shop_id": owner_shop_id
                        }

                        st.session_state["page"] = "owner_dashboard"
                        st.session_state["portal"] = "owner_dashboard"

                        st.success("Login successful!")
                        st.rerun()

        # ==================================
        # SECURITY MESSAGE
        # ==================================

        st.markdown("""
            <div class="security-note">
                🛡️ Secure Admin Access
                <br>
                Only authorized shop owners can access this portal.
            </div>

            <div class="footer-text">
                © 2026 Smart Ration-BPL | Fair Price Shop Management System
            </div>
        """, unsafe_allow_html=True)
