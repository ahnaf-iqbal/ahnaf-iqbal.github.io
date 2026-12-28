"""Enclosed Education section: split B.Sc. card with CGPA stat panel + 2-column HSC & SSC cards."""

import reflex as rx

from portfolio import styles
from portfolio.data import (
    EDUCATION_EARLIER,
    EDUCATION_HEADER,
    EDUCATION_PRIMARY,
    EDUCATION_SECONDARY,
)


def _primary_education_card() -> rx.Component:
    """Render the featured B.Sc. CSE card with left academic details & right CGPA stat panel."""
    item = EDUCATION_PRIMARY
    logo_src = rx.color_mode_cond(
        light=item["logo"],
        dark=item.get("logo_dark", item["logo"]),
    )

    left_col = rx.box(
        rx.hstack(
            rx.box(
                rx.image(
                    src=logo_src,
                    alt=f"{item['institution']} logo",
                    height="42px",
                    width="auto",
                    max_width="52px",
                    object_fit="contain",
                ),
                height="44px",
                min_width="44px",
                display="flex",
                align_items="center",
                justify_content="center",
                flex_shrink="0",
            ),
            rx.text(
                item["period"],
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="500",
                letter_spacing="0.06em",
                color=styles.TEXT_MUTED,
            ),
            align="center",
            spacing="3",
        ),
        rx.vstack(
            rx.heading(
                item["degree"],
                as_="h3",
                class_name="heading-balance",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size=rx.breakpoints(initial="22px", md="25px"),
                font_weight="500",
                line_height="1.2",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                item["institution"],
                font_family=styles.FONT_SANS,
                font_size="14.5px",
                font_weight="600",
                color=styles.ACCENT,
            ),
            spacing="1",
            align="start",
            margin_top="14px",
        ),
        rx.vstack(
            *[
                rx.hstack(
                    rx.box(
                        width="5px",
                        height="5px",
                        border_radius=styles.RADIUS_PILL,
                        background=styles.ACCENT,
                        margin_top="9px",
                        flex_shrink="0",
                    ),
                    rx.text(
                        rx.text.span(
                            bullet["lead"] + " ",
                            font_weight="600",
                            color=styles.TEXT_PRIMARY,
                        ),
                        bullet["text"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="13.5px",
                        line_height="1.62",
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
            margin_top="16px",
        ),
        flex="1",
        min_width="0",
        padding=rx.breakpoints(initial="20px", md="26px"),
    )

    right_stat_panel = rx.flex(
        rx.text(
            "CGPA",
            font_family=styles.FONT_MONO,
            font_size="11px",
            font_weight="600",
            letter_spacing="0.12em",
            color=styles.TEXT_MUTED,
        ),
        rx.hstack(
            rx.text(
                "3.92",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size=rx.breakpoints(initial="36px", md="42px"),
                font_weight="600",
                line_height="1",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                "/ 4.00",
                font_family=styles.FONT_MONO,
                font_size="14px",
                font_weight="500",
                color=styles.TEXT_MUTED,
                padding_bottom="4px",
            ),
            align="end",
            spacing="2",
            margin_top="4px",
        ),
        # Glowing teal progress bar (3.92 / 4.00 = 98%)
        rx.box(
            rx.box(
                width="98%",
                height="100%",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 10px rgba(82, 115, 106, 0.32)",
                    dark="0 0 12px rgba(139, 176, 166, 0.40)",
                ),
            ),
            width="100%",
            height="4px",
            border_radius=styles.RADIUS_PILL,
            background=styles.BORDER_SUBTLE,
            margin_y="14px",
            overflow="hidden",
        ),
        rx.text(
            "HIGHEST DISTINCTION",
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.08em",
            color=styles.ACCENT,
        ),
        rx.text(
            "Vice Chancellor's & Dean's List",
            font_family=styles.FONT_SANS,
            font_size="12px",
            color=styles.TEXT_MUTED,
            margin_top="4px",
        ),
        direction="column",
        justify="center",
        align="start",
        width=rx.breakpoints(initial="100%", md="270px"),
        flex_shrink="0",
        padding=rx.breakpoints(initial="18px 20px", md="26px"),
        border_top=rx.breakpoints(initial=f"1px solid {styles.BORDER_SUBTLE}", md="none"),
        border_left=rx.breakpoints(initial="none", md=f"1px solid {styles.BORDER_SUBTLE}"),
        style={
            "background": rx.color_mode_cond(
                light="linear-gradient(135deg, rgba(82, 115, 106, 0.05) 0%, transparent 100%)",
                dark="linear-gradient(135deg, rgba(139, 176, 166, 0.06) 0%, transparent 100%)",
            ),
        },
    )

    return rx.flex(
        left_col,
        right_stat_panel,
        direction=rx.breakpoints(initial="column", md="row"),
        align="stretch",
        width="100%",
        border_radius="18px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        overflow="hidden",
    )


def _secondary_education_card(item: dict) -> rx.Component:
    """Render one compact HSC, SSC, JSC, or PSC card with bottom GPA & optional badge footer."""
    logo = item.get("logo")
    badge = item.get("badge")

    logo_el = (
        rx.image(
            src=logo,
            alt=f"{item['institution']} logo",
            height="36px",
            width="auto",
            max_width="40px",
            object_fit="contain",
            flex_shrink="0",
        )
        if logo
        else rx.box(
            rx.icon("graduation-cap", size=18, color=styles.ACCENT),
            width="36px",
            height="36px",
            border_radius=styles.RADIUS_TAG,
            background=styles.ACCENT_TINT,
            border="1px solid",
            border_color=styles.ACCENT_BORDER,
            display="flex",
            align_items="center",
            justify_content="center",
            flex_shrink="0",
        )
    )

    badge_el = (
        rx.box(
            rx.text(
                badge,
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="500",
                color=styles.ACCENT,
                white_space="nowrap",
            ),
            padding="4px 10px",
            border_radius=styles.RADIUS_TAG,
            background=styles.ACCENT_TINT,
            border="1px solid",
            border_color=styles.ACCENT_BORDER,
        )
        if badge
        else rx.box()
    )

    return rx.flex(
        rx.box(
            rx.flex(
                logo_el,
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
                        item["degree"],
                        as_="h3",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size=rx.breakpoints(initial="18px", md="20px"),
                        font_weight="500",
                        line_height="1.25",
                        color=styles.TEXT_PRIMARY,
                    ),
                    spacing="1",
                    align="start",
                ),
                align="center",
                gap="12px",
                width="100%",
            ),
            rx.vstack(
                rx.text(
                    item["institution"],
                    font_family=styles.FONT_SANS,
                    font_size="13.5px",
                    font_weight="600",
                    color=styles.TEXT_SECONDARY,
                ),
                rx.text(
                    item["board"],
                    font_family=styles.FONT_SANS,
                    font_size="12px",
                    color=styles.TEXT_MUTED,
                ),
                spacing="1",
                align="start",
                margin_top="10px",
            ),
            width="100%",
        ),
        # Bottom footer: GPA 5.00 / 5.00 on left, Without 4th Subject badge on right
        rx.flex(
            rx.hstack(
                rx.text(
                    "GPA",
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    color=styles.TEXT_MUTED,
                ),
                rx.text(
                    "5.00",
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_size="22px",
                    font_weight="600",
                    line_height="1",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.text(
                    "/ 5.00",
                    font_family=styles.FONT_MONO,
                    font_size="12px",
                    color=styles.TEXT_MUTED,
                ),
                align="baseline",
                spacing="1",
            ),
            badge_el,
            justify="between",
            align="center",
            gap="10px",
            wrap="wrap",
            width="100%",
            padding_top="14px",
            margin_top="14px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        direction="column",
        justify="between",
        width="100%",
        padding=rx.breakpoints(initial="18px", md="22px"),
        border_radius="18px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _mobile_education_view() -> rx.Component:
    """Compact glanceable mobile Education card (<768px) with bold 3.92 CGPA pill & expandable details."""
    primary = EDUCATION_PRIMARY
    all_milestones = EDUCATION_SECONDARY + EDUCATION_EARLIER
    logo_src = rx.color_mode_cond(
        light=primary["logo"],
        dark=primary.get("logo_dark", primary["logo"]),
    )

    return rx.box(
        rx.el.button(
            rx.flex(
                rx.vstack(
                    rx.text(
                        EDUCATION_HEADER["kicker"],
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    rx.flex(
                        rx.image(
                            src=logo_src,
                            alt=f"{primary['institution']} logo",
                            height="22px",
                            width="auto",
                            max_width="28px",
                            object_fit="contain",
                            flex_shrink="0",
                        ),
                        rx.text(
                            "BRAC University · B.Sc. CSE",
                            font_family=styles.FONT_SANS,
                            font_size="15px",
                            font_weight="700",
                            letter_spacing="-0.015em",
                            color=styles.TEXT_PRIMARY,
                            text_align="left",
                        ),
                        align="center",
                        gap="8px",
                    ),
                    rx.text(
                        "Highest Distinction · Tap for thesis & HSC/SSC 5.00",
                        font_family=styles.FONT_SANS,
                        font_size="11.5px",
                        color=styles.TEXT_MUTED,
                        text_align="left",
                    ),
                    spacing="1",
                    align="start",
                    flex="1",
                    min_width="0",
                ),
                rx.flex(
                    rx.box(
                        rx.text(
                            "3.92 CGPA",
                            font_family=styles.FONT_MONO,
                            font_size="11px",
                            font_weight="700",
                            color=styles.ACCENT_SOLID_TEXT,
                            white_space="nowrap",
                        ),
                        padding="5px 10px",
                        border_radius=styles.RADIUS_PILL,
                        background=styles.ACCENT_SOLID_BG,
                        flex_shrink="0",
                    ),
                    rx.box(
                        rx.icon("chevron-down", size=15),
                        class_name="mob-acc-chevron",
                        color=styles.TEXT_MUTED,
                    ),
                    align="center",
                    gap="6px",
                    flex_shrink="0",
                ),
                justify="between",
                align="center",
                gap="10px",
                width="100%",
            ),
            type="button",
            class_name="mob-edu-summary-btn",
            custom_attrs={"data-mob-acc-btn": "1", "aria-expanded": "false"},
        ),
        # Expandable Education Drawer (Honors, WasteRefine thesis, HSC/SSC/JSC/PSC 5.00)
        rx.vstack(
            rx.box(height="1px", width="100%", background=styles.BORDER_SUBTLE),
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
                            rx.text.span(
                                bullet["lead"] + " ",
                                font_weight="600",
                                color=styles.TEXT_PRIMARY,
                            ),
                            bullet["text"],
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            line_height="1.55",
                            color=styles.TEXT_SECONDARY,
                        ),
                        align="start",
                        gap="8px",
                    )
                    for bullet in primary["bullets"]
                ],
                spacing="2",
                align="start",
                width="100%",
            ),
            rx.text(
                "EARLIER MILESTONES · GPA 5.00",
                font_family=styles.FONT_MONO,
                font_size="10px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.TEXT_MUTED,
                padding_top="6px",
            ),
            rx.vstack(
                *[
                    rx.flex(
                        rx.vstack(
                            rx.text(
                                m["degree"],
                                font_family=styles.FONT_SANS,
                                font_size="13px",
                                font_weight="600",
                                color=styles.TEXT_PRIMARY,
                            ),
                            rx.text(
                                f"{m['institution']} · {m['period'].split('·')[0].strip()}",
                                font_family=styles.FONT_SANS,
                                font_size="11.5px",
                                color=styles.TEXT_MUTED,
                            ),
                            spacing="0",
                            align="start",
                            flex="1",
                            min_width="0",
                        ),
                        rx.box(
                            rx.text(
                                "5.00",
                                font_family=styles.FONT_MONO,
                                font_size="11px",
                                font_weight="600",
                                color=styles.ACCENT,
                            ),
                            padding="3px 8px",
                            border_radius=styles.RADIUS_TAG,
                            background=styles.ACCENT_TINT,
                            border="1px solid",
                            border_color=styles.ACCENT_BORDER,
                            flex_shrink="0",
                        ),
                        justify="between",
                        align="center",
                        gap="8px",
                        width="100%",
                        padding="9px 11px",
                        border_radius="12px",
                        background=styles.BG_SURFACE_INNER,
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                    )
                    for m in all_milestones
                ],
                spacing="2",
                width="100%",
            ),
            spacing="3",
            align="start",
            width="100%",
            padding_top="12px",
            class_name="mob-acc-body is-collapsed",
            custom_attrs={"data-mob-acc-body": "1"},
        ),
        width="100%",
        display=rx.breakpoints(initial="block", md="none"),
        class_name="mob-acc-wrap",
    )


def education_section() -> rx.Component:
    """Render the enclosed 03 · EDUCATION section (compact card on mobile, full grid on desktop)."""
    header = rx.vstack(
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
                EDUCATION_HEADER["kicker"],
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
            EDUCATION_HEADER["title"],
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="30px", sm="36px", md="42px"),
            font_weight="500",
            line_height="1.15",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
            max_width="700px",
        ),
        rx.text(
            EDUCATION_HEADER["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="15px",
            line_height="1.65",
            color=styles.TEXT_SECONDARY,
            max_width="640px",
        ),
        spacing="3",
        align="start",
        width="100%",
    )

    return rx.el.section(
        rx.box(
            _mobile_education_view(),
            rx.vstack(
                header,
                _primary_education_card(),
                rx.grid(
                    *[_secondary_education_card(item) for item in EDUCATION_SECONDARY],
                    columns=rx.breakpoints(initial="1", md="2"),
                    gap="16px",
                    width="100%",
                ),
                rx.grid(
                    *[_secondary_education_card(item) for item in EDUCATION_EARLIER],
                    columns=rx.breakpoints(initial="1", md="2"),
                    gap="16px",
                    width="100%",
                    class_name="edu-extra-row is-collapsed",
                    custom_attrs={"data-edu-extra": "1"},
                ),
                rx.vstack(
                    rx.el.button(
                        rx.text(
                            "Show earlier milestones (JSC & PSC)",
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            custom_attrs={"data-edu-toggle-label": "1"},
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
                            "data-edu-toggle": "1",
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
                        "View earlier milestones: 2011 – 2015",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_MUTED,
                        custom_attrs={"data-edu-toggle-hint": "1"},
                    ),
                    align="center",
                    spacing="2",
                    width="100%",
                    padding_top="4px",
                ),
                spacing="5",
                align="start",
                width="100%",
                display=rx.breakpoints(initial="none", md="flex"),
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="16px 18px", md="36px"),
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
        id="education",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
        custom_attrs={"data-edu-section": "1"},
    )
