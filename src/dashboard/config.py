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

# Colorblind-safe palette (validated with the project's dataviz palette checker).
NAVY = "#16243A"
ORANGE = "#F47230"
BLUE = "#257DE0"
AQUA = "#00B894"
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
    "browser": GREY,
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
