DOMAIN_HOME = "cours/01 Data Communication Network Basics/Home.md"
SUBSECTION_TITLES = {
    "01 Data Communication Network Basics": "Data Communication Network Basics",
    "02 Network Reference Models": "Network Reference Models",
    "03 Network Device Operating Systems": "Network Device Operating Systems",
}


def on_nav(nav, **kwargs):
    """Rename the three subsection labels while preserving generated URLs."""
    home = next((page for page in nav.pages if page.file.src_uri == DOMAIN_HOME), None)
    if home is None or home.parent is None:
        return

    for item in home.parent.children:
        if item.is_section and item.title in SUBSECTION_TITLES:
            item.title = SUBSECTION_TITLES[item.title]
