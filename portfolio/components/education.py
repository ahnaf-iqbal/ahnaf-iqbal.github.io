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
    """Compact glanceable mobile Education stack (<768px): BRACU card + HSC/SSC 2-col card + JSC/PSC dropdown."""
    primary = EDUCATION_PRIMARY
    rumc_logo = EDUCATION_SECONDARY[0]["logo"]
    logo_src = rx.color_mode_cond(
        light=primary["logo"],
        dark=primary.get("logo_dark", primary["logo"]),
    )

    secondary_tiles = [
        ("HSC · 2020", "Science", "GPA 5.00", "Without 4th Subject"),
        ("SSC · 2018", "Science", "GPA 5.00", "Without 4th Subject"),
    ]

    bracu_card = rx.box(
        rx.vstack(
            # Full-width Institution Header Row (zero awkward date wrapping)
            rx.hstack(
                rx.box(
                    rx.image(
                        src=logo_src,
                        alt=f"{primary['institution']} logo",
                        height="28px",
                        width="auto",
                        max_width="32px",
                        object_fit="contain",
                    ),
                    width="40px",
                    height="40px",
                    border_radius="12px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    flex_shrink="0",
                    class_name="mob-edu-logo-well",
                ),
                rx.vstack(
                    rx.text(
                        primary["institution"],
                        font_family=styles.FONT_SANS,
                        font_size="15px",
                        font_weight="700",
                        line_height="1.2",
                        color=styles.TEXT_PRIMARY,
                    ),
                    rx.text(
                        "Jan 2022 – May 2026 · Dhaka",
                        font_family=styles.FONT_SANS,
                        font_size="12px",
                        line_height="1.35",
                        color=styles.TEXT_MUTED,
                    ),
                    spacing="0",
                    align="start",
                    min_width="0",
                ),
                align="center",
                spacing="3",
                width="100%",
            ),
            # Degree Title
            rx.heading(
                "B.Sc. in Computer Science & Engineering",
                as_="h3",
                font_family=styles.FONT_SANS,
                font_size="19px",
                font_weight="700",
                line_height="1.22",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
                margin_top="2px",
            ),
            # Full-width CGPA Stat Bar with Highest Distinction + 98% Progress Fill
            rx.vstack(
                rx.flex(
                    rx.vstack(
                        rx.text(
                            "CGPA",
                            font_family=styles.FONT_MONO,
                            font_size="10px",
                            font_weight="600",
                            letter_spacing="0.14em",
                            color=styles.TEXT_MUTED,
                        ),
                        rx.hstack(
                            rx.text(
                                "3.92",
                                font_family=styles.FONT_SANS,
                                font_size="22px",
                                font_weight="700",
                                line_height="1",
                                letter_spacing="-0.02em",
                                color=styles.ACCENT,
                            ),
                            rx.text(
                                "/ 4.00",
                                font_family=styles.FONT_MONO,
                                font_size="12px",
                                font_weight="500",
                                color=styles.TEXT_MUTED,
                            ),
                            align="baseline",
                            spacing="1",
                            margin_top="2px",
                        ),
                        spacing="0",
                        align="start",
                    ),
                    rx.vstack(
                        rx.box(
                            rx.text(
                                "Highest Distinction",
                                font_family=styles.FONT_SANS,
                                font_size="11px",
                                font_weight="600",
                                color=styles.ACCENT,
                                white_space="nowrap",
                            ),
                            padding="3px 10px",
                            border_radius=styles.RADIUS_PILL,
                            class_name="mob-edu-distinction-chip",
                        ),
                        rx.text(
                            "VC's & Dean's List",
                            font_family=styles.FONT_SANS,
                            font_size="11px",
                            color=styles.TEXT_MUTED,
                            white_space="nowrap",
                        ),
                        spacing="1",
                        align="end",
                    ),
                    justify="between",
                    align="center",
                    gap="10px",
                    width="100%",
                ),
                # 98% Progress Fill Track
                rx.box(
                    rx.box(
                        width="98%",
                        height="100%",
                        border_radius=styles.RADIUS_PILL,
                        background=styles.ACCENT,
                    ),
                    width="100%",
                    height="4px",
                    border_radius=styles.RADIUS_PILL,
                    overflow="hidden",
                    class_name="mob-edu-progress-track",
                ),
                spacing="2",
                width="100%",
                class_name="mob-edu-stat-strip",
            ),
            # Thesis highlight line
            rx.text(
                "Thesis: WasteRefine · DINOv2 Vision AI",
                font_family=styles.FONT_MONO,
                font_size="11.5px",
                line_height="1.45",
                color=styles.TEXT_MUTED,
            ),
            spacing="3",
            align="start",
            width="100%",
            padding="16px",
        ),
        # Expandable Honors & Core Focus footer inside the card
        rx.box(
            rx.el.button(
                rx.text(
                    "Honors & Core Focus",
                    font_family=styles.FONT_SANS,
                    font_size="13.5px",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.box(
                    rx.icon("chevron-down", size=16, color=styles.TEXT_SECONDARY),
                    class_name="mob-acc-chevron",
                ),
                type="button",
                class_name="mob-acc-trigger mob-edu-inner-trigger",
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
                            rx.text.span(
                                bullet["lead"] + " ",
                                font_weight="600",
                                color=styles.TEXT_PRIMARY,
                            ),
                            bullet["text"],
                            font_family=styles.FONT_SANS,
                            font_size="12.5px",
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
                class_name="mob-acc-body mob-edu-inner-body is-collapsed",
                custom_attrs={"data-mob-acc-body": "1"},
            ),
            class_name="mob-acc-wrap mob-edu-card-acc",
            width="100%",
        ),
        width="100%",
        class_name="mob-edu-card",
    )

    rumc_card = rx.box(
        rx.vstack(
            rx.flex(
                rx.hstack(
                    rx.box(
                        rx.image(
                            src=rumc_logo,
                            alt="Rajuk Uttara Model College logo",
                            height="24px",
                            width="auto",
                            max_width="28px",
                            object_fit="contain",
                        ),
                        width="32px",
                        height="32px",
                        border_radius="10px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        flex_shrink="0",
                        class_name="mob-edu-logo-well",
                    ),
                    rx.text(
                        "Rajuk Uttara Model College",
                        font_family=styles.FONT_SANS,
                        font_size="13px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        line_height="1.25",
                    ),
                    align="center",
                    spacing="2",
                    flex="1",
                    min_width="0",
                ),
                rx.text(
                    "Dhaka Board",
                    font_family=styles.FONT_SANS,
                    font_size="11px",
                    color=styles.TEXT_MUTED,
                    white_space="nowrap",
                    flex_shrink="0",
                ),
                justify="between",
                align="center",
                gap="8px",
                width="100%",
            ),
            rx.grid(
                *[
                    rx.vstack(
                        rx.text(
                            exam,
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            font_weight="700",
                            color=styles.TEXT_PRIMARY,
                        ),
                        rx.text(
                            stream,
                            font_family=styles.FONT_SANS,
                            font_size="11.5px",
                            color=styles.TEXT_MUTED,
                        ),
                        rx.text(
                            gpa,
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="700",
                            color=styles.ACCENT,
                            margin_top="4px",
                        ),
                        rx.text(
                            note,
                            font_family=styles.FONT_MONO,
                            font_size="9.5px",
                            color=styles.TEXT_MUTED,
                        ),
                        spacing="0",
                        align="start",
                        width="100%",
                        class_name="mob-edu-mini-card",
                    )
                    for exam, stream, gpa, note in secondary_tiles
                ],
                columns="2",
                gap="10px",
                width="100%",
            ),
            spacing="3",
            align="start",
            width="100%",
            padding="14px",
        ),
        width="100%",
        class_name="mob-edu-card",
    )

    earlier_dropdown = rx.box(
        rx.el.button(
            rx.text(
                "Earlier Milestones (JSC & PSC)",
                font_family=styles.FONT_SANS,
                font_size="13px",
                font_weight="600",
                color=styles.TEXT_PRIMARY,
                white_space="nowrap",
            ),
            rx.box(
                rx.icon("chevron-down", size=16, color=styles.TEXT_SECONDARY),
                class_name="mob-acc-chevron",
            ),
            type="button",
            class_name="mob-acc-trigger mob-edu-earlier-trigger",
            custom_attrs={"data-mob-acc-btn": "1", "aria-expanded": "false"},
        ),
        rx.box(
            rx.grid(
                *[
                    rx.vstack(
                        rx.hstack(
                            rx.image(
                                src=m["logo"],
                                alt=f"{m['institution']} logo",
                                height="20px",
                                width="auto",
                                max_width="22px",
                                object_fit="contain",
                                flex_shrink="0",
                            ),
                            rx.text(
                                f"{'JSC' if 'JSC' in m['degree'] else 'PSC'} · {m['period'].split('·')[0].strip()}",
                                font_family=styles.FONT_SANS,
                                font_size="12.5px",
                                font_weight="700",
                                color=styles.TEXT_PRIMARY,
                            ),
                            align="center",
                            spacing="2",
                        ),
                        rx.text(
                            m["institution"],
                            font_family=styles.FONT_SANS,
                            font_size="11px",
                            line_height="1.3",
                            color=styles.TEXT_MUTED,
                            margin_top="2px",
                        ),
                        rx.text(
                            "GPA 5.00",
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            font_weight="700",
                            color=styles.ACCENT,
                            margin_top="4px",
                        ),
                        spacing="0",
                        align="start",
                        width="100%",
                        class_name="mob-edu-mini-card",
                    )
                    for m in EDUCATION_EARLIER
                ],
                columns="2",
                gap="10px",
                width="100%",
            ),
            class_name="mob-acc-body mob-edu-earlier-body is-collapsed",
            custom_attrs={"data-mob-acc-body": "1"},
        ),
        width="100%",
        class_name="mob-acc-wrap mob-edu-earlier-wrap",
    )

    return rx.vstack(
        rx.vstack(
            rx.text(
                EDUCATION_HEADER["kicker"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                "Academic Foundation",
                as_="h2",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size="28px",
                font_weight="500",
                line_height="1.15",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        bracu_card,
        rumc_card,
        earlier_dropdown,
        spacing="3",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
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
