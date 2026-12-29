"""Enclosed Experience Timeline section inspired by nahidhassan.dev."""

import reflex as rx

from portfolio import styles
from portfolio.data import EXPERIENCE, EXPERIENCE_HEADER


def _skill_pill(tag: str) -> rx.Component:
    return rx.box(
        rx.text(
            tag,
            font_family=styles.FONT_MONO,
            font_size="11px",
            font_weight="500",
            color=styles.TEXT_SECONDARY,
        ),
        padding="4px 10px",
        border_radius=styles.RADIUS_TAG,
        background=styles.BG_SURFACE,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _exp_selector_tab(item: dict, idx: int) -> rx.Component:
    """Render a compact role selector chip under the top-right Experience photo panel."""
    is_first = idx == 0
    return rx.el.button(
        rx.box(
            width="4px",
            height="4px",
            border_radius=styles.RADIUS_PILL,
            class_name="ec-tab-dot",
            flex_shrink="0",
        ),
        rx.text(
            item["short_tab"],
            font_family=styles.FONT_MONO,
            font_size="10px",
            line_height="1.2",
            white_space="nowrap",
        ),
        class_name="ec-tab is-active" if is_first else "ec-tab",
        custom_attrs={
            "data-ec-tab": str(idx),
            "type": "button",
        },
        display="inline-flex",
        align_items="center",
        gap="4px",
        padding="3px 8px",
        border_radius=styles.RADIUS_TAG,
        cursor="pointer",
    )


def _experience_photo_panel() -> rx.Component:
    """Compact 16:9 top-right photo showcase sized to fit strictly within the Experience header."""
    initial = EXPERIENCE[0]
    first_photo = initial["photos"][0]
    initial_total = len(initial["photos"])

    return rx.box(
        # Completely unobstructed 16:9 photo (click to open full-res lightbox with title & caption)
        rx.box(
            rx.image(
                src=first_photo["src"],
                alt=first_photo["title"],
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                cursor="pointer",
                class_name="photo-showcase-img",
                custom_attrs={
                    "data-ec-preview-img": "1",
                    "data-cert-trigger": "1",
                    "data-cert-src": first_photo["src"],
                    "data-cert-title": first_photo["title"],
                    "data-cert-issuer": first_photo["caption"],
                },
            ),
            # Hidden data store of all slides across Unilever & BRACU TA
            rx.box(
                *[
                    rx.box(
                        custom_attrs={
                            "data-ec-slide": "1",
                            "data-ec-role-idx": str(role_idx),
                            "data-src": photo["src"],
                            "data-title": photo["title"],
                            "data-caption": photo["caption"],
                        }
                    )
                    for role_idx, item in enumerate(EXPERIENCE)
                    for photo in item["photos"]
                ],
                display="none",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 9",
            border_radius="11px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
        ),
        # Title + subcontext caption + slide arrows cleanly BELOW the image (matching Extracurricular)
        rx.flex(
            rx.vstack(
                rx.text(
                    first_photo["title"],
                    font_family=styles.FONT_SANS,
                    font_size="12.5px",
                    font_weight="600",
                    line_height="1.3",
                    color=styles.TEXT_PRIMARY,
                    custom_attrs={"data-ec-preview-title": "1"},
                ),
                rx.text(
                    first_photo["caption"],
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    color=styles.TEXT_MUTED,
                    line_height="1.3",
                    custom_attrs={"data-ec-preview-caption": "1"},
                ),
                spacing="0",
                align="start",
                flex="1",
                min_width="0",
            ),
            rx.hstack(
                rx.el.button(
                    rx.icon("chevron-left", size=13),
                    class_name="pg-nav-btn",
                    custom_attrs={
                        "data-ec-slide-prev": "1",
                        "type": "button",
                        "aria-label": "Previous work photo",
                    },
                ),
                rx.text(
                    f"1 / {initial_total}",
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    font_weight="600",
                    color=styles.TEXT_SECONDARY,
                    white_space="nowrap",
                    custom_attrs={"data-ec-slide-counter": "1"},
                ),
                rx.el.button(
                    rx.icon("chevron-right", size=13),
                    class_name="pg-nav-btn",
                    custom_attrs={
                        "data-ec-slide-next": "1",
                        "type": "button",
                        "aria-label": "Next work photo",
                    },
                ),
                align="center",
                spacing="1",
                flex_shrink="0",
            ),
            justify="between",
            align="center",
            gap="10px",
            padding="9px 2px 6px 2px",
            width="100%",
        ),
        # Compact bottom role selector strip
        rx.flex(
            *[_exp_selector_tab(item, idx) for idx, item in enumerate(EXPERIENCE)],
            wrap="wrap",
            gap="6px",
            padding_top="6px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
            width="100%",
        ),
        width="100%",
        max_width=rx.breakpoints(initial="100%", md="370px"),
        padding="9px",
        border_radius="16px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        flex_shrink="0",
        custom_attrs={"data-ec-preview-box": "1"},
    )


def _experience_card(item: dict, idx: int, is_last: bool) -> rx.Component:
    return rx.flex(
        # Left vertical timeline track + glowing teal dot
        rx.flex(
            rx.box(
                width="10px",
                height="10px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 4px rgba(82, 115, 106, 0.16)",
                    dark="0 0 0 5px rgba(139, 176, 166, 0.16)",
                ),
                margin_top="8px",
                flex_shrink="0",
            ),
            rx.box(
                width="1px",
                flex="1",
                background=styles.BORDER_SUBTLE,
                margin_top="8px",
                display="none" if is_last else "block",
            ),
            direction="column",
            align="center",
            width="20px",
            flex_shrink="0",
        ),
        # Right enclosed timeline item card
        rx.vstack(
            rx.box(
                rx.flex(
                    rx.image(
                        src=rx.color_mode_cond(
                            light=item["logo"],
                            dark=item.get("logo_dark", item["logo"]),
                        ),
                        alt=f"{item['company']} logo",
                        height="48px",
                        width="auto",
                        max_width="56px",
                        object_fit="contain",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            item["period"],
                            font_family=styles.FONT_MONO,
                            font_size="11px",
                            font_weight="500",
                            letter_spacing="0.06em",
                            color=styles.TEXT_MUTED,
                        ),
                        rx.heading(
                            item["role"],
                            as_="h3",
                            class_name="heading-balance",
                            font_family=styles.FONT_DISPLAY_SERIF,
                            font_size=rx.breakpoints(initial="20px", md="22px"),
                            font_weight="500",
                            line_height="1.2",
                            color=styles.TEXT_PRIMARY,
                        ),
                        rx.flex(
                            rx.text(
                                item["company"],
                                font_family=styles.FONT_SANS,
                                font_size="14px",
                                font_weight="600",
                                color=styles.ACCENT,
                            ),
                            rx.text("·", color=styles.TEXT_MUTED),
                            rx.text(
                                item["location"],
                                font_family=styles.FONT_SANS,
                                font_size="13.5px",
                                color=styles.TEXT_SECONDARY,
                            ),
                            wrap="wrap",
                            align="center",
                            gap="8px",
                        ),
                        spacing="1",
                        align="start",
                        width="100%",
                    ),
                    align="center",
                    gap="14px",
                    width="100%",
                ),
                rx.box(
                    rx.text(
                        item["overview"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="13.5px",
                        line_height="1.65",
                        color=styles.TEXT_PRIMARY,
                    ),
                    class_name="exp-overview-glass",
                ),
                display="grid",
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="minmax(0, 1.25fr) minmax(0, 0.95fr)",
                ),
                gap=rx.breakpoints(initial="12px", lg="24px"),
                align_items="center",
                width="100%",
            ),
            rx.box(height="1px", width="100%", background=styles.BORDER_SUBTLE),
            rx.vstack(
                *[
                    rx.flex(
                        rx.box(
                            width="5px",
                            height="5px",
                            border_radius=styles.RADIUS_PILL,
                            background=styles.ACCENT,
                            margin_top="8px",
                            flex_shrink="0",
                        ),
                        rx.text(
                            bullet,
                            class_name="body-pretty",
                            font_family=styles.FONT_SANS,
                            font_size="14px",
                            line_height="1.6",
                            color=styles.TEXT_SECONDARY,
                        ),
                        align="start",
                        gap="10px",
                    )
                    for bullet in item["bullets"]
                ],
                spacing="2",
                align="start",
                width="100%",
            ),
            rx.flex(
                rx.flex(
                    *[_skill_pill(tag) for tag in item["tags"]],
                    wrap="wrap",
                    gap="6px",
                    align="center",
                ),
                (
                    rx.el.button(
                        rx.icon("award", size=13),
                        rx.text(
                            item["certificate"]["label"],
                            font_family=styles.FONT_MONO,
                            font_size="11.5px",
                            font_weight="600",
                        ),
                        rx.icon("arrow-up-right", size=13),
                        class_name="exp-cert-btn",
                        custom_attrs={
                            "data-cert-trigger": "1",
                            "data-cert-src": item["certificate"]["image"],
                            "data-cert-title": item["certificate"]["title"],
                            "data-cert-issuer": item["certificate"]["issuer"],
                            "type": "button",
                        },
                        display="inline-flex",
                        align_items="center",
                        gap="6px",
                        padding="5px 12px",
                        border_radius=styles.RADIUS_PILL,
                        cursor="pointer",
                        flex_shrink="0",
                    )
                    if item.get("certificate")
                    else rx.box()
                ),
                justify="between",
                align="center",
                wrap="wrap",
                gap="10px",
                padding_top="4px",
                width="100%",
            ),
            spacing="4",
            align="start",
            padding=rx.breakpoints(initial="18px", md="24px"),
            border_radius=styles.RADIUS_INNER,
            background=styles.BG_SURFACE_INNER,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            width="100%",
            class_name="ec-card is-active" if idx == 0 else "ec-card",
            custom_attrs={
                "data-ec-card": str(idx),
            },
        ),
        align="stretch",
        gap=rx.breakpoints(initial="12px", md="20px"),
        width="100%",
        custom_attrs={"data-ec-row": str(idx)},
    )


def _mobile_experience_pane(item: dict, idx: int) -> rx.Component:
    """Render one synced mobile Experience role card: role info first, swipeable photo strip at bottom."""
    photos = item["photos"]
    total_photos = len(photos)
    bullet_count = len(item["bullets"])
    first_short = photos[0]["title"].split("—")[0].strip()
    loc_chip = item.get("location", "Dhaka").split("·")[0].strip()
    if loc_chip == "Dhaka":
        loc_chip = "Dhaka, BD"

    photo_strip = rx.box(
        rx.box(
            *[
                rx.box(
                    rx.image(
                        src=p["src"],
                        alt=p["title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        loading="lazy" if idx > 0 or p_idx > 0 else "eager",
                        custom_attrs={
                            "data-cert-trigger": "1",
                            "data-cert-src": p["src"],
                            "data-cert-title": p["title"],
                            "data-cert-issuer": p["caption"],
                        },
                    ),
                    class_name="mob-photo-slide",
                    custom_attrs={
                        "data-slide-short": p["title"].split("—")[0].strip(),
                    },
                )
                for p_idx, p in enumerate(photos)
            ],
            class_name="mob-photo-track",
            custom_attrs={"data-mob-photo-track": "1"},
        ),
        rx.box(
            rx.text(
                f"1 / {total_photos} · {first_short}",
                font_family=styles.FONT_MONO,
                font_size="10px",
                font_weight="600",
                color="#F8FAFC",
                white_space="nowrap",
                overflow="hidden",
                text_overflow="ellipsis",
                max_width="250px",
                custom_attrs={"data-mob-photo-label": "1"},
            ),
            class_name="mob-photo-counter-pill",
        ),
        position="relative",
        width="100%",
        aspect_ratio="16 / 10",
        border_radius="14px",
        overflow="hidden",
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        background="#090E1A",
        margin_top="2px",
    )

    return rx.vstack(
        # Role title + company/dates + location chip + logo
        rx.flex(
            rx.image(
                src=rx.color_mode_cond(
                    light=item["logo"],
                    dark=item.get("logo_dark", item["logo"]),
                ),
                alt=f"{item['company']} logo",
                height="36px",
                width="auto",
                max_width="44px",
                object_fit="contain",
                flex_shrink="0",
            ),
            rx.vstack(
                rx.heading(
                    item["role"],
                    as_="h3",
                    font_family=styles.FONT_SANS,
                    font_size="18px",
                    font_weight="700",
                    line_height="1.2",
                    letter_spacing="-0.02em",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.text(
                    f"{item['company']} · {item['period'].split('·')[0].strip()}",
                    font_family=styles.FONT_SANS,
                    font_size="12.5px",
                    color=styles.TEXT_SECONDARY,
                ),
                rx.box(
                    rx.text(
                        loc_chip,
                        font_family=styles.FONT_SANS,
                        font_size="11px",
                        font_weight="500",
                        color=styles.TEXT_SECONDARY,
                    ),
                    padding="2px 9px",
                    border_radius="8px",
                    background=styles.BG_SURFACE,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    margin_top="4px",
                ),
                spacing="0",
                align="start",
                flex="1",
                min_width="0",
            ),
            align="start",
            gap="12px",
            width="100%",
        ),
        # Headline Metric Pill
        rx.flex(
            rx.box(
                width="6px",
                height="6px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                flex_shrink="0",
            ),
            rx.text(
                item.get("headline_metric", ""),
                font_family=styles.FONT_SANS,
                font_size="12.5px",
                font_weight="600",
                color=styles.ACCENT,
            ),
            align="center",
            gap="8px",
            width="100%",
            class_name="mob-metric-pill",
        ),
        # Compact 1-line summary
        rx.text(
            item.get("mobile_summary", item["overview"]),
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            line_height="1.55",
            color=styles.TEXT_SECONDARY,
            width="100%",
        ),
        # Collapsible Key Highlights Accordion
        rx.box(
            rx.el.button(
                rx.text(
                    f"Key Highlights ({bullet_count})",
                    font_family=styles.FONT_SANS,
                    font_size="13px",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.box(
                    rx.icon("chevron-down", size=15),
                    class_name="mob-acc-chevron",
                    color=styles.TEXT_MUTED,
                ),
                type="button",
                class_name="mob-acc-trigger",
                custom_attrs={"data-mob-acc-btn": "1", "aria-expanded": "false"},
            ),
            rx.vstack(
                *[
                    rx.flex(
                        rx.box(
                            width="5px",
                            height="5px",
                            border_radius=styles.RADIUS_PILL,
                            background=styles.ACCENT,
                            margin_top="7px",
                            flex_shrink="0",
                        ),
                        rx.text(
                            b,
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            line_height="1.58",
                            color=styles.TEXT_SECONDARY,
                        ),
                        align="start",
                        gap="8px",
                    )
                    for b in item["bullets"]
                ],
                spacing="2",
                align="start",
                width="100%",
                class_name="mob-acc-body is-collapsed",
                custom_attrs={"data-mob-acc-body": "1"},
            ),
            width="100%",
            class_name="mob-acc-wrap",
        ),
        # Compact skill tags
        rx.flex(
            *[_skill_pill(tag) for tag in item["tags"]],
            wrap="wrap",
            gap="6px",
            width="100%",
        ),
        # Swipeable 16:10 photo strip at the bottom
        photo_strip,
        spacing="3",
        align="start",
        width="100%",
        padding="16px",
        border_radius="18px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        class_name="mob-tab-pane is-active" if idx == 0 else "mob-tab-pane",
        custom_attrs={"data-mob-tab-pane": str(idx)},
    )


def _mobile_experience_view() -> rx.Component:
    """Compact mobile Experience (<768px): segmented role tabs controlling photo strip + role card."""
    return rx.vstack(
        rx.vstack(
            rx.text(
                EXPERIENCE_HEADER["kicker"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                "Work & Mentorship",
                as_="h2",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size="28px",
                font_weight="500",
                line_height="1.12",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        # Segmented Pill Bar
        rx.flex(
            *[
                rx.el.button(
                    item["short_tab"],
                    type="button",
                    class_name="mob-seg-btn is-active" if idx == 0 else "mob-seg-btn",
                    custom_attrs={"data-mob-tab-btn": str(idx)},
                )
                for idx, item in enumerate(EXPERIENCE)
            ],
            class_name="mob-seg-track",
            width="100%",
        ),
        rx.el.div(
            rx.el.span("←", aria_hidden="true"),
            rx.el.span("TAP TO SWITCH"),
            rx.el.span("→", aria_hidden="true"),
            class_name="mob-switch-hint",
        ),
        # Active Role Pane (only 1 visible at a time)
        rx.box(
            *[_mobile_experience_pane(item, idx) for idx, item in enumerate(EXPERIENCE)],
            width="100%",
        ),
        spacing="4",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
        custom_attrs={"data-mob-tab-group": "experience"},
    )


def experience_section() -> rx.Component:
    """Render the enclosed Experience section (segmented tabs on mobile, full timeline on desktop)."""
    total = len(EXPERIENCE)

    header_left = rx.vstack(
        rx.vstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 7px rgba(82, 115, 106, 0.14)",
                    dark="0 0 0 8px rgba(139, 176, 166, 0.14)",
                ),
                margin_left="6px",
                margin_bottom="6px",
            ),
            rx.text(
                EXPERIENCE_HEADER["kicker"],
                font_family=styles.FONT_SANS,
                font_size="11px",
                font_weight="500",
                letter_spacing="0.18em",
                color=styles.ACCENT,
            ),
            spacing="2",
            align="start",
        ),
        rx.heading(
            EXPERIENCE_HEADER["title"],
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="30px", sm="36px", md="42px"),
            font_weight="500",
            line_height="1.15",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
            max_width="640px",
        ),
        rx.text(
            EXPERIENCE_HEADER["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="15px",
            line_height="1.65",
            color=styles.TEXT_SECONDARY,
            max_width="560px",
        ),
        spacing="3",
        align="start",
        flex="1",
        min_width="0",
    )

    header = rx.flex(
        header_left,
        _experience_photo_panel(),
        direction=rx.breakpoints(initial="column", md="row"),
        justify="between",
        align=rx.breakpoints(initial="start", md="center"),
        gap=rx.breakpoints(initial="18px", md="28px"),
        width="100%",
    )

    return rx.el.section(
        rx.box(
            _mobile_experience_view(),
            rx.vstack(
                header,
                rx.vstack(
                    *[
                        _experience_card(item, idx, idx == total - 1)
                        for idx, item in enumerate(EXPERIENCE)
                    ],
                    spacing="5",
                    width="100%",
                ),
                spacing="7",
                align="start",
                width="100%",
                display=rx.breakpoints(initial="none", md="flex"),
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="18px", md="36px"),
            border_radius=styles.RADIUS_CARD,
            background=styles.BG_SURFACE,
            backdrop_filter="blur(18px)",
            border="1px solid",
            border_color=styles.BORDER_SURFACE,
            box_shadow=styles.SHADOW_CARD,
            class_name="glass-panel",
            style={
                "backgroundImage": rx.color_mode_cond(
                    light="radial-gradient(ellipse 55% 45% at 6% 4%, rgba(82, 115, 106, 0.06), transparent 70%)",
                    dark="radial-gradient(ellipse 55% 45% at 6% 4%, rgba(139, 176, 166, 0.07), transparent 70%)",
                ),
            },
            width="100%",
        ),
        id="experience",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
        custom_attrs={"data-ec-section": "1"},
    )
