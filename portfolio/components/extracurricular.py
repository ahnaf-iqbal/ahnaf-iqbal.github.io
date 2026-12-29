"""Enclosed Extracurricular Timeline section matching 01 Experience with a compact top-right photo frame."""

import reflex as rx

from portfolio import styles
from portfolio.data import EXTRACURRICULAR, EXTRACURRICULAR_HEADER


def _tag_pill(tag: str) -> rx.Component:
    """Render a compact skill/domain tag pill."""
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


def _selector_tab(item: dict, idx: int) -> rx.Component:
    """Render a compact selector chip under the top-right photo frame."""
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
        padding="3px 7px",
        border_radius=styles.RADIUS_TAG,
        cursor="pointer",
    )


def _photo_highlight_frame() -> rx.Component:
    """Render the top-right 16:9 unobstructed photo showcase with per-role multi-slide switcher."""
    initial = EXTRACURRICULAR[0]
    first_photo = initial["photos"][0]
    initial_total = len(initial["photos"])

    return rx.box(
        # Completely unobstructed 16:9 image stage (click to enlarge in global lightbox)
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
            # Hidden data store of all slides across all 4 roles for client-side JS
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
                    for role_idx, item in enumerate(EXTRACURRICULAR)
                    for photo in item["photos"]
                ],
                display="none",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 9",
            border_radius=styles.RADIUS_INNER,
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
        ),
        # Caption + mini slide controls cleanly BELOW the image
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
                        "aria-label": "Previous event photo",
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
                        "aria-label": "Next event photo",
                    },
                ),
                align="center",
                spacing="1",
                flex_shrink="0",
                custom_attrs={"data-ec-slide-controls": "1"},
            ),
            justify="between",
            align="center",
            gap="10px",
            padding="9px 2px 6px 2px",
            width="100%",
        ),
        # Compact single-row bottom role selector strip
        rx.flex(
            *[_selector_tab(item, idx) for idx, item in enumerate(EXTRACURRICULAR)],
            wrap=rx.breakpoints(initial="wrap", sm="nowrap"),
            justify="between",
            gap="4px",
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


def _activity_card(item: dict, idx: int, is_last: bool) -> rx.Component:
    """Render one full-width extracurricular timeline row matching 01 Experience."""
    is_first = idx == 0
    is_extra = idx >= 2
    logo_src = rx.color_mode_cond(
        light=item["logo"],
        dark=item.get("logo_dark", item["logo"]),
    )
    logo_scale = item.get("logo_scale", "1")

    row_classes = ["ec-timeline-row"]
    if is_first:
        row_classes.append("is-active")
    if is_extra:
        row_classes.append("is-collapsed")

    row_attrs = {"data-ec-row": str(idx)}
    if is_extra:
        row_attrs["data-ec-extra"] = "1"

    return rx.flex(
        # Left vertical timeline track + dot
        rx.flex(
            rx.box(
                class_name="ec-dot",
                width="10px",
                height="10px",
                border_radius=styles.RADIUS_PILL,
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
        # Full-width enclosed timeline item card
        rx.box(
            rx.flex(
                rx.box(
                    rx.image(
                        src=logo_src,
                        alt=f"{item['organization']} logo",
                        height="44px",
                        width="auto",
                        max_width=item.get("logo_max_width", "56px"),
                        object_fit="contain",
                        style={"transform": f"scale({logo_scale})"},
                    ),
                    height="46px",
                    min_width="46px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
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
                            item["organization"],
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
                width="100%",
                height="1px",
                background=styles.BORDER_SUBTLE,
                margin_y="16px",
            ),
            rx.vstack(
                *[
                    rx.hstack(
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
                            line_height="1.65",
                            color=styles.TEXT_SECONDARY,
                        ),
                        align="start",
                        spacing="3",
                        width="100%",
                    )
                    for bullet in item["bullets"]
                ],
                spacing="2",
                align="start",
                width="100%",
            ),
            rx.flex(
                rx.flex(
                    *[_tag_pill(tag) for tag in item["tags"]],
                    wrap="wrap",
                    gap="8px",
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
                margin_top="16px",
                width="100%",
            ),
            width="100%",
            padding=rx.breakpoints(initial="20px", md="24px"),
            border_radius="18px",
            background=styles.BG_SURFACE_INNER,
            class_name="ec-card is-active" if is_first else "ec-card",
            custom_attrs={
                "data-ec-card": str(idx),
                "data-ec-img": item["highlight_img"],
                "data-ec-title": item["highlight_title"],
            },
            cursor="pointer",
        ),
        align="stretch",
        gap=rx.breakpoints(initial="12px", md="18px"),
        width="100%",
        class_name=" ".join(row_classes),
        custom_attrs=row_attrs,
    )


def _mobile_activity_pane(item: dict, idx: int) -> rx.Component:
    """Render one synced mobile Extracurricular role card: role info first, swipeable photo strip at bottom."""
    photos = item["photos"]
    total_photos = len(photos)
    bullet_count = len(item["bullets"])
    first_short = photos[0]["title"].split("—")[0].strip()
    logo_src = rx.color_mode_cond(
        light=item["logo"],
        dark=item.get("logo_dark", item["logo"]),
    )
    loc_chip = item.get("location", "").strip()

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
        rx.flex(
            rx.image(
                src=logo_src,
                alt=f"{item['organization']} logo",
                height="34px",
                width="auto",
                max_width=item.get("logo_max_width", "44px"),
                object_fit="contain",
                flex_shrink="0",
            ),
            rx.vstack(
                rx.heading(
                    item["role"],
                    as_="h3",
                    font_family=styles.FONT_SANS,
                    font_size="17px",
                    font_weight="700",
                    line_height="1.2",
                    letter_spacing="-0.02em",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.text(
                    f"{item['organization']} · {item['period'].split('·')[0].strip()}",
                    font_family=styles.FONT_SANS,
                    font_size="12px",
                    color=styles.TEXT_SECONDARY,
                ),
                (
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
                    )
                    if loc_chip
                    else rx.fragment()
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
        rx.flex(
            rx.box(
                width="6px",
                height="6px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                flex_shrink="0",
            ),
            rx.text(
                item.get("headline_metric", item["period"]),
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
        rx.text(
            item.get("mobile_summary", item["bullets"][0]),
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            line_height="1.55",
            color=styles.TEXT_SECONDARY,
            width="100%",
        ),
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
        rx.flex(
            *[_tag_pill(tag) for tag in item["tags"]],
            wrap="wrap",
            gap="6px",
            width="100%",
        ),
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


def _mobile_extracurricular_view() -> rx.Component:
    """Compact mobile Extracurricular (<768px): 4-role segmented tabs + single active card."""
    return rx.vstack(
        rx.vstack(
            rx.text(
                EXTRACURRICULAR_HEADER["kicker"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                EXTRACURRICULAR_HEADER["title"],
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
        # 4-role Segmented Pill Bar
        rx.flex(
            *[
                rx.el.button(
                    item["short_tab"],
                    type="button",
                    class_name="mob-seg-btn is-active" if idx == 0 else "mob-seg-btn",
                    custom_attrs={"data-mob-tab-btn": str(idx)},
                )
                for idx, item in enumerate(EXTRACURRICULAR)
            ],
            class_name="mob-seg-track mob-seg-scroll",
            width="100%",
        ),
        rx.el.div(
            rx.el.span("←", aria_hidden="true"),
            rx.el.span("TAP TO SWITCH"),
            rx.el.span("→", aria_hidden="true"),
            class_name="mob-switch-hint",
        ),
        rx.box(
            *[_mobile_activity_pane(item, idx) for idx, item in enumerate(EXTRACURRICULAR)],
            width="100%",
        ),
        spacing="4",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
        custom_attrs={"data-mob-tab-group": "extracurricular"},
    )


def extracurricular_section() -> rx.Component:
    """Render the enclosed Extracurricular section (segmented tabs on mobile, timeline on desktop)."""
    total = len(EXTRACURRICULAR)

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
                EXTRACURRICULAR_HEADER["kicker"],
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
            EXTRACURRICULAR_HEADER["title"],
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
            EXTRACURRICULAR_HEADER["subtitle"],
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

    header_row = rx.flex(
        header_left,
        _photo_highlight_frame(),
        direction=rx.breakpoints(initial="column", md="row"),
        justify="between",
        align=rx.breakpoints(initial="start", md="center"),
        gap=rx.breakpoints(initial="20px", md="32px"),
        width="100%",
    )

    return rx.el.section(
        rx.box(
            _mobile_extracurricular_view(),
            rx.vstack(
                header_row,
                rx.vstack(
                    *[
                        _activity_card(item, idx, idx == total - 1)
                        for idx, item in enumerate(EXTRACURRICULAR)
                    ],
                    spacing="5",
                    width="100%",
                ),
                rx.vstack(
                    rx.el.button(
                        rx.text(
                            "Show more (+2 older roles)",
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            custom_attrs={"data-ec-toggle-label": "1"},
                        ),
                        rx.box(
                            rx.icon("arrow-down", size=14),
                            class_name="ec-icon-down",
                            display="inline-flex",
                            align_items="center",
                            color=styles.ACCENT,
                        ),
                        rx.box(
                            rx.icon("arrow-up", size=14),
                            class_name="ec-icon-up",
                            display="inline-flex",
                            align_items="center",
                            color=styles.ACCENT,
                        ),
                        class_name="ec-toggle-btn",
                        custom_attrs={
                            "data-ec-toggle": "1",
                            "type": "button",
                            "aria-expanded": "false",
                        },
                        display="inline-flex",
                        align_items="center",
                        gap="8px",
                        padding="9px 18px",
                        border_radius=styles.RADIUS_PILL,
                        cursor="pointer",
                    ),
                    rx.text(
                        "View older roles: 2016 – 2019",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_MUTED,
                        custom_attrs={"data-ec-toggle-hint": "1"},
                    ),
                    align="center",
                    spacing="2",
                    width="100%",
                    padding_top="4px",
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
        id="extracurricular",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
        custom_attrs={"data-ec-section": "1"},
    )
