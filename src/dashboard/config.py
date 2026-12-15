"""Central configuration: file paths, color palette, and page settings.

Paths are resolved relative to this file rather than the process's working
directory, so the app behaves the same whether it's launched as
`streamlit run app.py` from the repo root, from Streamlit Community Cloud, or
imported directly by the test suite.
"""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "capstone_data" / "outputs"
TABLES_DIR = DATA_DIR / "tables"
FIGURES_DIR = DATA_DIR / "figures"

# Colorblind-safe palette, validated with the project's dataviz palette checker
# (node scripts/validate_palette.js "<hex,hex,...>" --mode light). GREY is kept
# for baseline-vs-highlight charts (e.g. "old metric" vs "fixed metric"), where
# it's paired with only one or two saturated colors. It is NOT used in the
# four-color segment set below: next to AQUA it fails the validator's CVD and
# normal-vision separation checks, so AMBER takes that slot instead.
NAVY = "#16243A"
ORANGE = "#F47230"
BLUE = "#257DE0"
AQUA = "#00B894"
AMBER = "#F2A600"
GREY = "#9AA7B7"
INK = "#191919"
INK_MUTED = "#666666"

# Shared segment ordering/coloring, used by both the Segments and
# Channels & budget tabs so the two stay visually consistent.
SEGMENT_ORDER = ["checkout_abandoner", "cart_abandoner", "viewer", "browser"]
SEGMENT_COLORS = {
    "checkout_abandoner": ORANGE,
    "cart_abandoner": BLUE,
    "viewer": AQUA,
    "browser": AMBER,
}
SEGMENT_LABELS = {
    "checkout_abandoner": "Checkout abandoners",
    "cart_abandoner": "Cart abandoners",
    "viewer": "Viewers",
    "browser": "Browsers",
}

PAGE_CONFIG = {
    "page_title": "Google Merchandise Store - Returning Visitors",
    "page_icon": "📈",
    "layout": "wide",
}

TAB_LABELS = [
    "Overview",
    "Check-in funnel",
    "Segments",
    "Channels & budget",
    "Measurement plan",
    "About & data",
]
