"""Calcora — All-in-One Calculator. Streamlit entry point."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from ui.components import install_client_side_navigation
from ui.state import init_session_state
from ui.styles import inject_global_styles

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

st.set_page_config(
    page_title="Calcora · All-in-One Calculator",
    page_icon=str(ASSETS / "logo-mark.svg"),
    layout="wide",
    # "auto" keeps the sidebar open on desktop and collapses it on phones.
    initial_sidebar_state="auto",
    menu_items={
        "Get help": None,
        "Report a bug": None,
        "About": (
            "Calcora is a private, all-in-one calculator suite built with Streamlit. "
            "Calculation history stays in your browser session. Currency rates are "
            "provided by the free open.er-api.com service."
        ),
    },
)

init_session_state()
inject_global_styles()
install_client_side_navigation()

st.logo(
    str(ASSETS / "logo.svg"),
    size="large",
    icon_image=str(ASSETS / "logo-mark.svg"),
    link=None,
)

pages = {
    "Workspace": [
        st.Page(
            "app_pages/home.py",
            title="Overview",
            icon=":material/space_dashboard:",
            url_path="overview",
            default=True,
        ),
    ],
    "Calculators": [
        st.Page(
            "app_pages/basic.py",
            title="Basic calculator",
            icon=":material/calculate:",
            url_path="basic-calculator",
        ),
        st.Page(
            "app_pages/percentage.py",
            title="Percentage",
            icon=":material/percent:",
            url_path="percentage-calculator",
        ),
        st.Page(
            "app_pages/discount.py",
            title="Discount",
            icon=":material/sell:",
            url_path="discount-calculator",
        ),
        st.Page(
            "app_pages/age.py",
            title="Age calculator",
            icon=":material/cake:",
            url_path="age-calculator",
        ),
        st.Page(
            "app_pages/units.py",
            title="Unit converter",
            icon=":material/straighten:",
            url_path="unit-converter",
        ),
        st.Page(
            "app_pages/scientific.py",
            title="Scientific",
            icon=":material/functions:",
            url_path="scientific-calculator",
        ),
        st.Page(
            "app_pages/currency.py",
            title="Currency converter",
            icon=":material/currency_exchange:",
            url_path="currency-converter",
        ),
        st.Page(
            "app_pages/tax.py",
            title="Tax calculator",
            icon=":material/receipt_long:",
            url_path="tax-calculator",
        ),
    ],
    "Library": [
        st.Page(
            "app_pages/history.py",
            title="Calculation history",
            icon=":material/history:",
            url_path="history",
        ),
    ],
}

navigation = st.navigation(pages, position="sidebar")
navigation.run()

# Sidebar footer is rendered after the active page so it always sits below the
# navigation menu. Pages themselves never add sidebar content.
with st.sidebar:
    st.html(
        """
        <div class="sidebar-note">
            <div class="sidebar-note-icon"><span class="material-symbols-rounded" aria-hidden="true">verified_user</span></div>
            <div>
                <strong>Private by default</strong>
                <span>History lives only in this browser session — never on a shared database.</span>
            </div>
        </div>
        <div class="sidebar-meta">Calcora v1.0 · 9 tools<br>Free services only</div>
        """
    )
