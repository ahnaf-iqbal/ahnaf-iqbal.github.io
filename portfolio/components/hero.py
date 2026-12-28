"""Above-the-fold enclosed 2-column Bento Hero: 3D Photo Orbit (left) + Changing Intro (right)."""

import reflex as rx

from portfolio import styles
from portfolio.data import ABOUT_PHOTOS, CONTACT, PROFILE, ROTATING_PHRASES


def _github_svg() -> rx.Component:
    return rx.el.svg(
        rx.el.path(
            d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
        ),
        view_box="0 0 24 24",
        width="15",
        height="15",
        fill="currentColor",
        aria_hidden="true",
    )


def _linkedin_svg() -> rx.Component:
    return rx.el.svg(
        rx.el.path(
            d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
        ),
        view_box="0 0 24 24",
        width="15",
        height="15",
        fill="currentColor",
        aria_hidden="true",
    )


def _social_link(label: str, href: str, icon_name: str, external: bool = True) -> rx.Component:
    if icon_name == "github":
        icon_el: rx.Component = _github_svg()
    elif icon_name == "linkedin":
        icon_el = _linkedin_svg()
    else:
        icon_el = rx.icon(icon_name, size=15)

    return rx.link(
        rx.flex(
            icon_el,
            rx.text(label, font_size="14px", font_weight="500"),
            align="center",
            gap="6px",
        ),
        href=href,
        is_external=external,
        color=styles.TEXT_SECONDARY,
        text_decoration="none",
        transition=styles.TRANSITION_STANDARD,
        _hover={"color": styles.ACCENT},
    )


def _initial_slot(idx: int, total: int) -> str:
    if idx == 0:
        return "0"
    if idx == 1:
        return "3"
    if idx == total - 1:
        return "1"
    return "2"


def _photo_orbit_showcase() -> rx.Component:
    """Left Hero Showcase: full-frame jarif.info/about-style 3D rotating portrait orbit."""
    total = len(ABOUT_PHOTOS)
    cards = [
        rx.box(
            rx.image(
                src=photo["src"],
                alt=f"Md. Ahnaf Iqbal — {photo['title']} ({photo['caption']})",
                loading="eager" if idx < 3 else "lazy",
                style={
                    "objectPosition": photo["object_position"],
                    "transform": f"scale({photo['scale']})",
                    "transformOrigin": photo["transform_origin"],
                },
            ),
            class_name="photo-orbit-card",
            data_slot=_initial_slot(idx, total),
            data_title=photo["title"],
        )
        for idx, photo in enumerate(ABOUT_PHOTOS)
    ]

    return rx.flex(
        rx.box(
            *cards,
            class_name="photo-orbit-stage",
            data_photo_orbit="1",
            role="region",
            aria_label="Interactive 3D rotating portrait gallery",
            title="Click to cycle photos",
        ),
        align="center",
        justify="center",
        width="100%",
        height="100%",
    )


def _rotating_phrase_slot() -> rx.Component:
    """Overflow-masked per-character vertical slide phrase rotator (dfyzen.com style)."""
    phrase_nodes = []
    for p_idx, phrase in enumerate(ROTATING_PHRASES):
        char_spans = [
            rx.el.span(
                "\u00A0" if ch == " " else ch,
                class_name="rot-char",
                style={"--i": str(c_idx)},
            )
            for c_idx, ch in enumerate(phrase)
        ]
        phrase_nodes.append(
            rx.el.span(
                *char_spans,
                class_name="rot-phrase is-active" if p_idx == 0 else "rot-phrase",
                aria_hidden="true",
            )
        )

    return rx.el.span(
        rx.el.span(
            *phrase_nodes,
            class_name="rot-viewport",
            data_rotating_text="1",
        ),
        rx.el.span(", ".join(ROTATING_PHRASES), class_name="sr-only"),
        display="block",
        width="100%",
    )


def _stat_tile(stat: dict) -> rx.Component:
    is_highlighted = bool(stat.get("highlighted"))
    value_parts: list[rx.Component | str] = [stat["value"]]
    if stat.get("accent_suffix"):
        value_parts.append(
            rx.text(
                stat["accent_suffix"],
                as_="span",
                color=styles.ACCENT,
            )
        )

    return rx.vstack(
        rx.text(
            stat["label"],
            font_family=styles.FONT_SANS,
            font_size="11px",
            font_weight="500",
            letter_spacing="0.14em",
            color=styles.TEXT_MUTED,
            line_height="1.45",
        ),
        rx.text(
            *value_parts,
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="36px", sm="42px"),
            font_weight="500",
            color=styles.ACCENT if is_highlighted else styles.TEXT_PRIMARY,
            line_height="1.05",
            letter_spacing="-0.02em",
            class_name="dark-gradient-text" if is_highlighted else None,
        ),
        rx.text(
            stat["description"],
            font_family=styles.FONT_SANS,
            font_size="14px",
            font_weight="400",
            color=styles.TEXT_SECONDARY,
            line_height="1.65",
        ),
        spacing="3",
        align="start",
        padding="20px",
        border_radius=styles.RADIUS_INNER,
        background=styles.ACCENT_TINT if is_highlighted else styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.ACCENT_BORDER if is_highlighted else styles.BORDER_SUBTLE,
        width="100%",
        height="100%",
    )


def _intro_bento_card() -> rx.Component:
    """Right Bento Card: Hi, I'm Ahnaf Iqbal + changing text + CTAs + proof stats."""
    return rx.vstack(
        rx.vstack(
            rx.flex(
                rx.box(
                    width="8px",
                    height="8px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT_GRADIENT,
                    flex_shrink="0",
                ),
                rx.text(
                    PROFILE["kicker"],
                    font_family=styles.FONT_MONO,
                    font_size="12px",
                    font_weight="500",
                    letter_spacing="0.06em",
                    color=styles.TEXT_SECONDARY,
                ),
                align="center",
                gap="8px",
            ),
            rx.heading(
                rx.el.span(
                    rx.text(
                        "Hi, I'm ",
                        as_="span",
                        color=styles.TEXT_SECONDARY,
                        font_weight="500",
                    ),
                    rx.text(
                        "Ahnaf Iqbal",
                        as_="span",
                        color=styles.TEXT_PRIMARY,
                        font_weight="700",
                    ),
                    rx.text(
                        ", building",
                        as_="span",
                        color=styles.TEXT_SECONDARY,
                        font_weight="500",
                    ),
                    display="block",
                ),
                _rotating_phrase_slot(),
                rx.el.span(
                    "designed to solve",
                    display="block",
                    color=styles.TEXT_SECONDARY,
                    font_weight="500",
                ),
                rx.el.span(
                    "real-world problems.",
                    class_name="mono-accent",
                ),
                as_="h1",
                class_name="heading-balance",
                font_family=styles.FONT_SANS,
                font_size=rx.breakpoints(initial="28px", sm="38px", md="44px"),
                line_height="1.18",
                letter_spacing="-0.025em",
                max_width="640px",
            ),
            rx.text(
                "Focused on turning ",
                rx.text(
                    "technical innovation into commercial value",
                    as_="span",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                ),
                ". As a BRAC University CSE graduate (Highest Distinction) and former "
                "R&D intern at Unilever, I build integrated software, intelligent "
                "systems, and connected hardware around real business needs to automate "
                "bottlenecks and optimize operational workflows.",
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size=rx.breakpoints(initial="16px", md="18px"),
                font_weight="400",
                line_height="1.68",
                letter_spacing="-0.005em",
                color=styles.TEXT_SECONDARY,
                max_width="620px",
            ),
            rx.flex(
                rx.link(
                    rx.flex(
                        rx.text("Explore projects", font_size="14px", font_weight="600"),
                        rx.icon("arrow-right", size=16),
                        align="center",
                        gap="8px",
                    ),
                    href="#projects",
                    class_name="btn-press hero-primary-cta",
                    display="inline-flex",
                    align_items="center",
                    padding="11px 22px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT_SOLID_BG,
                    color=styles.ACCENT_SOLID_TEXT,
                    text_decoration="none",
                    _hover={"background": styles.ACCENT_SOLID_HOVER},
                ),
                rx.link(
                    "About me",
                    href="#about",
                    class_name="btn-press",
                    display="inline-flex",
                    align_items="center",
                    padding="11px 20px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BUTTON_SECONDARY_BG,
                    color=styles.TEXT_PRIMARY,
                    border="1px solid",
                    border_color=styles.BUTTON_SECONDARY_BORDER,
                    font_size="14px",
                    font_weight="500",
                    text_decoration="none",
                    _hover={
                        "background": styles.BUTTON_SECONDARY_HOVER,
                        "border_color": styles.BORDER_STRONG,
                    },
                ),
                rx.link(
                    rx.flex(
                        rx.icon("file-text", size=15),
                        rx.text("View CV", font_size="14px", font_weight="500"),
                        rx.icon("arrow-up-right", size=14),
                        align="center",
                        gap="6px",
                    ),
                    href=CONTACT["cv_url"],
                    is_external=True,
                    class_name="btn-press",
                    display="inline-flex",
                    align_items="center",
                    padding="11px 18px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BUTTON_SECONDARY_BG,
                    color=styles.TEXT_PRIMARY,
                    border="1px solid",
                    border_color=styles.BUTTON_SECONDARY_BORDER,
                    text_decoration="none",
                    _hover={
                        "background": styles.BUTTON_SECONDARY_HOVER,
                        "border_color": styles.BORDER_STRONG,
                    },
                ),
                wrap="wrap",
                align="center",
                gap="12px",
                padding_top="4px",
            ),
            rx.flex(
                _social_link("GitHub", PROFILE["github_url"], "github", external=True),
                _social_link("LinkedIn", PROFILE["linkedin_url"], "linkedin", external=True),
                _social_link(
                    PROFILE["email"],
                    f"mailto:{PROFILE['email']}",
                    "mail",
                    external=False,
                ),
                wrap="wrap",
                align="center",
                gap="18px",
                padding_top="4px",
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        rx.box(
            *[_stat_tile(stat) for stat in PROFILE["hero_stats"]],
            display="grid",
            grid_template_columns=rx.breakpoints(
                initial="1fr",
                md="repeat(3, minmax(0, 1fr))",
            ),
            gap="12px",
            align_items="stretch",
            width="100%",
            padding_top="8px",
        ),
        spacing="5",
        justify="between",
        align="start",
        padding=rx.breakpoints(initial="24px", md="32px"),
        border_radius=styles.RADIUS_CARD,
        background=styles.BG_SURFACE,
        backdrop_filter="blur(18px)",
        border="1px solid",
        border_color=styles.BORDER_SURFACE,
        box_shadow=styles.SHADOW_CARD,
        class_name="glass-panel",
        width="100%",
        height="100%",
    )


def _mobile_hero_card() -> rx.Component:
    """Compact touch-native mobile Hero (<768px): 3D photo orbit + rotating headline + 3-col bento KPIs."""
    total = len(ABOUT_PHOTOS)
    orbit_cards = [
        rx.box(
            rx.image(
                src=photo["src"],
                alt=f"Md. Ahnaf Iqbal — {photo['title']} ({photo['caption']})",
                loading="eager" if idx < 3 else "lazy",
                style={
                    "objectPosition": photo["object_position"],
                    "transform": f"scale({photo['scale']})",
                    "transformOrigin": photo["transform_origin"],
                },
            ),
            class_name="photo-orbit-card",
            data_slot=_initial_slot(idx, total),
            data_title=photo["title"],
        )
        for idx, photo in enumerate(ABOUT_PHOTOS)
    ]

    kpi_cells = [
        rx.el.button(
            rx.flex(
                rx.text(
                    stat["value"],
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_size="24px",
                    font_weight="600",
                    line_height="1.05",
                    letter_spacing="-0.02em",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.icon("info", size=11, color=styles.TEXT_MUTED, style={"opacity": "0.65"}),
                justify="between",
                align="start",
                width="100%",
            ),
            rx.text(
                stat.get("short_label", stat["label"]),
                font_family=styles.FONT_SANS,
                font_size="11px",
                font_weight="500",
                line_height="1.3",
                color=styles.TEXT_SECONDARY,
                text_align="left",
                margin_top="4px",
            ),
            type="button",
            class_name="mobile-kpi-tile btn-press",
            custom_attrs={
                "data-kpi-trigger": "1",
                "data-kpi-label": stat["label"],
                "data-kpi-value": stat["value"],
                "data-kpi-desc": stat["description"],
                "aria-label": f"{stat['value']} {stat['label']} — tap for details",
            },
        )
        for stat in PROFILE["hero_stats"]
    ]

    return rx.vstack(
        # Compact 3D rotating photo swapping orbit (same mechanic as desktop!)
        rx.flex(
            rx.box(
                *orbit_cards,
                class_name="photo-orbit-stage mobile-orbit-stage",
                data_photo_orbit="1",
                role="region",
                aria_label="Interactive 3D rotating portrait gallery",
                title="Tap to cycle photos",
            ),
            align="center",
            justify="center",
            width="100%",
        ),
        # Compact glass card containing status kicker, animated rotating headline, CTAs & 3-col KPIs
        rx.vstack(
            rx.flex(
                rx.box(
                    width="7px",
                    height="7px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT_GRADIENT,
                    flex_shrink="0",
                ),
                rx.text(
                    "DHAKA, BD · OPEN TO AI, DATA & R&D",
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    font_weight="500",
                    letter_spacing="0.06em",
                    color=styles.TEXT_SECONDARY,
                ),
                align="center",
                gap="7px",
            ),
            rx.heading(
                rx.el.span(
                    rx.text(
                        "Hi, I'm ",
                        as_="span",
                        color=styles.TEXT_SECONDARY,
                        font_weight="500",
                    ),
                    rx.text(
                        "Ahnaf Iqbal",
                        as_="span",
                        color=styles.TEXT_PRIMARY,
                        font_weight="700",
                    ),
                    rx.text(
                        ", building",
                        as_="span",
                        color=styles.TEXT_SECONDARY,
                        font_weight="500",
                    ),
                    display="block",
                ),
                _rotating_phrase_slot(),
                rx.el.span(
                    "designed to solve",
                    display="block",
                    color=styles.TEXT_SECONDARY,
                    font_weight="500",
                ),
                rx.el.span(
                    "real-world problems.",
                    class_name="mono-accent",
                ),
                as_="h1",
                class_name="heading-balance",
                font_family=styles.FONT_SANS,
                font_size="23px",
                line_height="1.2",
                letter_spacing="-0.025em",
                width="100%",
            ),
            rx.text(
                "Focused on turning ",
                rx.text(
                    "technical innovation into commercial value",
                    as_="span",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                ),
                ". As a BRAC University CSE graduate (Highest Distinction) and former "
                "R&D intern at Unilever, I build integrated software, intelligent "
                "systems, and connected hardware around real business needs to automate "
                "bottlenecks and optimize operational workflows.",
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size="13.5px",
                font_weight="400",
                line_height="1.58",
                color=styles.TEXT_SECONDARY,
                width="100%",
            ),
            # Compact 2-button CTA Row
            rx.flex(
                rx.link(
                    rx.flex(
                        rx.text("Explore Projects", font_size="13px", font_weight="600"),
                        rx.icon("arrow-up-right", size=14),
                        align="center",
                        gap="6px",
                    ),
                    href="#projects",
                    class_name="btn-press hero-primary-cta",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    flex="1",
                    padding="10px 14px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT_SOLID_BG,
                    color=styles.ACCENT_SOLID_TEXT,
                    text_decoration="none",
                    white_space="nowrap",
                ),
                rx.link(
                    "About Me",
                    href="#about",
                    class_name="btn-press",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    padding="10px 13px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BUTTON_SECONDARY_BG,
                    color=styles.TEXT_PRIMARY,
                    border="1px solid",
                    border_color=styles.BUTTON_SECONDARY_BORDER,
                    font_size="12.5px",
                    font_weight="500",
                    text_decoration="none",
                    white_space="nowrap",
                ),
                rx.link(
                    rx.flex(
                        rx.text("CV", font_size="12.5px", font_weight="600"),
                        rx.icon("arrow-up-right", size=12),
                        align="center",
                        gap="3px",
                    ),
                    href=CONTACT["cv_url"],
                    is_external=True,
                    class_name="btn-press",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    padding="10px 13px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BUTTON_SECONDARY_BG,
                    color=styles.TEXT_PRIMARY,
                    border="1px solid",
                    border_color=styles.BUTTON_SECONDARY_BORDER,
                    text_decoration="none",
                    white_space="nowrap",
                ),
                align="center",
                gap="8px",
                width="100%",
                padding_top="2px",
            ),
            # 3-Column Horizontal Bento KPI Row (tap any tile for full explanation)
            rx.grid(
                *kpi_cells,
                columns="3",
                gap="8px",
                width="100%",
                padding_top="2px",
            ),
            spacing="3",
            align="start",
            width="100%",
            padding="18px 16px",
            border_radius=styles.RADIUS_CARD,
            background=styles.BG_SURFACE,
            backdrop_filter="blur(18px)",
            border="1px solid",
            border_color=styles.BORDER_SURFACE,
            box_shadow=styles.SHADOW_CARD,
            class_name="glass-panel",
        ),
        spacing="3",
        align="center",
        width="100%",
        class_name="mobile-hero-card",
        display=rx.breakpoints(initial="flex", md="none"),
    )


def hero() -> rx.Component:
    """Render the 2-column Hero on desktop/tablet and compact swipeable Hero on mobile."""
    return rx.el.section(
        rx.box(
            _mobile_hero_card(),
            rx.box(
                _photo_orbit_showcase(),
                _intro_bento_card(),
                display=rx.breakpoints(initial="none", md="grid"),
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="minmax(0, 0.92fr) minmax(0, 1.18fr)",
                ),
                gap=rx.breakpoints(initial="24px", lg="32px"),
                align_items="center",
                width="100%",
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            width="100%",
        ),
        id="home",
        scroll_margin_top="88px",
        width="100%",
        padding_top=rx.breakpoints(initial="74px", md="104px"),
        padding_x=rx.breakpoints(initial="14px", md="24px"),
    )
