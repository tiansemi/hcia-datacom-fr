DOMAIN_HOME = "cours/01 Data Communication Network Basics/Home.md"
SUBSECTION_TITLES = {
    "01 Data Communication Network Basics": "Data Communication Network Basics",
    "02 Network Reference Models": "Network Reference Models",
    "03 Network Device Operating Systems": "Network Device Operating Systems",
}

# Ordre des unités dans le sommaire officiel du domaine 01.
LESSON_ORDER = {
    "01 Data Communication Network Basics": (
        "Data Communication Network.md",
        "Data Communication Network Devices.md",
        "Data Communication Process.md",
        "Network Engineering and Network Engineers.md",
    ),
    "02 Network Reference Models": (
        "Applications and Data.md",
        "Network Reference Models and Standard Protocols.md",
        "Data Communication Process.md",
    ),
    "03 Network Device Operating Systems": (
        "Operating System Overview.md",
        "Logging In to Network Devices.md",
        "Configuring Network Devices.md",
    ),
}


def on_nav(nav, **kwargs):
    """Organise la barre latérale du domaine 01 selon le sommaire officiel."""
    home = next((page for page in nav.pages if page.file.src_uri == DOMAIN_HOME), None)
    if home is None or home.parent is None:
        return

    # La page d’accueil reste publiée et accessible depuis le sommaire général.
    home.parent.children = [item for item in home.parent.children if item is not home]
    for section in home.parent.children:
        if not section.is_section or section.title not in SUBSECTION_TITLES:
            continue

        order = {name: index for index, name in enumerate(LESSON_ORDER[section.title])}
        section.title = SUBSECTION_TITLES[section.title]
        section.children.sort(
            key=lambda item: order.get(item.file.src_uri.rsplit("/", 1)[-1], len(order))
            if item.is_page else len(order)
        )
