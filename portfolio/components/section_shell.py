"""Reusable enclosed section container for consistent bento panels across the portfolio."""

import reflex as rx

from portfolio import styles


def section_shell(
    *children: rx.Component,
    section_id: str,
    kicker: str,
    title: str,
    subtitle: str | None = None,
) -> rx.Component:
    """Wrap a portfolio section in a consistent enclosed rounded card over the canvas."""
    header_items: list[rx.Component] = [
        rx.text(
            kicker,
            font_family=styles.FONT_MONO,
            font_size="12px",
            font_weight="500",
            letter_spacing="0.08em",
            color=styles.ACCENT,
        ),
        rx.heading(
            title,
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_SANS,
            font_size=rx.breakpoints(initial="26px", md="32px"),
            font_weight="700",
            line_height="1.2",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
        ),
    ]
    if subtitle:
        header_items.append(
            rx.text(
                subtitle,
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size="15px",
                line_height="1.6",
                color=styles.TEXT_SECONDARY,
                max_width="640px",
            )
        )

    return rx.el.section(
        rx.box(
            rx.vstack(
                rx.vstack(*header_items, spacing="2", align="start", width="100%"),
                *children,
                spacing="6",
                align="start",
                width="100%",
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="24px", md="36px"),
            border_radius=styles.RADIUS_CARD,
            background=styles.BG_SURFACE,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            box_shadow=styles.SHADOW_CARD,
            width="100%",
        ),
        id=section_id,
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="16px", md="24px"),
    )
