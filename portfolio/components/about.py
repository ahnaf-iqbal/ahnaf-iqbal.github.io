"""Enclosed 04 About section modeled on nahidhassan.dev/#about (portrait left + 2 editorial cards right)."""

import reflex as rx

from portfolio import styles
from portfolio.data import ABOUT


def _editorial_card(card: dict) -> rx.Component:
    """Render one calm editorial card ('What I care about' or 'Current direction')."""
    return rx.box(
        rx.heading(
            card["heading"],
            as_="h3",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="22px", md="26px"),
            font_weight="500",
            line_height="1.2",
            letter_spacing="-0.015em",
            color=styles.TEXT_PRIMARY,
        ),
        rx.vstack(
            *[
                rx.text(
                    paragraph,
                    class_name="body-pretty",
                    font_family=styles.FONT_SANS,
                    font_size="14.5px",
                    line_height="1.68",
                    color=styles.TEXT_SECONDARY,
                )
                for paragraph in card["paragraphs"]
            ],
            spacing="3",
            align="start",
            width="100%",
            margin_top="10px",
        ),
        width="100%",
        padding=rx.breakpoints(initial="20px", md="24px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def about_section() -> rx.Component:
    """Render the enclosed 04 · ABOUT section."""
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
                ABOUT["kicker"],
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
            ABOUT["title"],
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="30px", sm="36px", md="44px"),
            font_weight="500",
            line_height="1.12",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
            max_width="760px",
        ),
        rx.text(
            ABOUT["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="15px",
            line_height="1.68",
            color=styles.TEXT_SECONDARY,
            max_width="680px",
        ),
        spacing="3",
        align="start",
        width="100%",
    )

    portrait_frame = rx.box(
        rx.image(
            src=ABOUT["portrait"],
            alt="Md. Ahnaf Iqbal portrait",
            position=rx.breakpoints(initial="relative", lg="absolute"),
            inset=rx.breakpoints(initial="auto", lg="0"),
            width="100%",
            height="100%",
            object_fit="cover",
            object_position="50% 22%",
            display="block",
        ),
        position="relative",
        width="100%",
        height="100%",
        min_height=rx.breakpoints(initial="320px", lg="0px"),
        border_radius="20px",
        overflow="hidden",
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        background=styles.BG_SURFACE_INNER,
    )

    return rx.el.section(
        rx.box(
            rx.vstack(
                header,
                rx.grid(
                    portrait_frame,
                    rx.vstack(
                        *[_editorial_card(card) for card in ABOUT["cards"]],
                        spacing="4",
                        width="100%",
                    ),
                    columns=rx.breakpoints(initial="1", lg="2"),
                    gap="20px",
                    width="100%",
                    align_items="stretch",
                    class_name="about-split-grid",
                ),
                spacing="5",
                align="start",
                width="100%",
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="24px", md="32px"),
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
        id="about",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="16px", md="24px"),
    )
