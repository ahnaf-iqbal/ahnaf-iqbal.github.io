"""Enclosed 08 Photography section: left editorial story, right 16:9 clicked gallery & award frame."""

import reflex as rx

from portfolio import styles
from portfolio.data import PHOTOGRAPHY_SECTION


def _photo_tag(label: str) -> rx.Component:
    """Render an uppercase pill tag at the bottom of the Photography story card."""
    return rx.box(
        rx.text(
            label,
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="500",
            letter_spacing="0.1em",
            color=styles.TEXT_SECONDARY,
        ),
        padding="5px 11px",
        border_radius=styles.RADIUS_PILL,
        background=styles.BG_SURFACE,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        display="inline-flex",
        align_items="center",
    )


def _story_panel() -> rx.Component:
    """Left panel: MY JOURNEY & PASSION narrative (2 balanced paragraphs) + tags."""
    data = PHOTOGRAPHY_SECTION
    paragraphs = [p.strip() for p in data["story"].split("\n\n") if p.strip()]

    return rx.flex(
        rx.vstack(
            rx.hstack(
                rx.text(
                    data["card_kicker"],
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    font_weight="600",
                    letter_spacing="0.14em",
                    color=styles.ACCENT,
                ),
                rx.text("·", color=styles.TEXT_MUTED),
                rx.text(
                    data["card_years"],
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    color=styles.TEXT_MUTED,
                ),
                align="center",
                spacing="2",
            ),
            rx.vstack(
                *[
                    rx.text(
                        para,
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="16px",
                        line_height="1.95",
                        color=styles.TEXT_SECONDARY,
                    )
                    for para in paragraphs
                ],
                spacing="5",
                align="start",
                width="100%",
                margin_top="14px",
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        rx.flex(
            *[_photo_tag(t) for t in data["tags"]],
            wrap="wrap",
            gap="7px",
            margin_top="20px",
            width="100%",
        ),
        direction="column",
        justify="between",
        width="100%",
        min_width="0",
        height="100%",
        overflow="hidden",
        padding=rx.breakpoints(initial="20px", md="28px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _clicked_gallery_card() -> rx.Component:
    """Right-top panel: interactive 16:9 carousel of clicked photos (unobstructed image + caption below)."""
    shots = PHOTOGRAPHY_SECTION["shots"]
    first = shots[0]
    total = len(shots)

    return rx.box(
        # Completely unobstructed 16:9 image stage (click to enlarge)
        rx.box(
            rx.image(
                src=first["src"],
                alt=first["title"],
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                cursor="pointer",
                class_name="photo-showcase-img",
                custom_attrs={
                    "data-pg-img": "1",
                    "data-cert-trigger": "1",
                    "data-cert-src": first["src"],
                    "data-cert-title": first["title"],
                    "data-cert-issuer": first["caption"],
                },
            ),
            # Hidden data store of all 11 frames for client-side carousel JS
            rx.box(
                *[
                    rx.box(
                        custom_attrs={
                            "data-pg-item": str(idx),
                            "data-src": s["src"],
                            "data-title": s["title"],
                            "data-caption": s["caption"],
                        }
                    )
                    for idx, s in enumerate(shots)
                ],
                display="none",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 9",
            border_radius="14px",
            overflow="hidden",
            background="#090E1A",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        # Caption + Controls cleanly BELOW the image (never hides photo content!)
        rx.vstack(
            rx.flex(
                rx.text(
                    "SELECTED FRAMES",
                    font_family=styles.FONT_MONO,
                    font_size="9.5px",
                    font_weight="600",
                    letter_spacing="0.12em",
                    color=styles.ACCENT,
                ),
                rx.hstack(
                    *[
                        rx.el.button(
                            class_name="pg-dot is-active" if idx == 0 else "pg-dot",
                            custom_attrs={
                                "data-pg-dot": str(idx),
                                "type": "button",
                                "aria-label": f"Show photo {idx + 1}",
                            },
                        )
                        for idx in range(total)
                    ],
                    spacing="1",
                    align="center",
                ),
                justify="between",
                align="center",
                wrap="wrap",
                gap="6px",
                width="100%",
            ),
            rx.flex(
                rx.vstack(
                    rx.text(
                        first["title"],
                        font_family=styles.FONT_SANS,
                        font_size="12.5px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        line_height="1.25",
                        white_space="nowrap",
                        overflow="hidden",
                        text_overflow="ellipsis",
                        width="100%",
                        custom_attrs={"data-pg-title": "1"},
                    ),
                    rx.text(
                        first["caption"],
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        color=styles.TEXT_SECONDARY,
                        white_space="nowrap",
                        overflow="hidden",
                        text_overflow="ellipsis",
                        width="100%",
                        custom_attrs={"data-pg-caption": "1"},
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
                        custom_attrs={"data-pg-prev": "1", "type": "button", "aria-label": "Previous photo"},
                    ),
                    rx.text(
                        f"01 / {str(total).zfill(2)}",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        color=styles.TEXT_SECONDARY,
                        white_space="nowrap",
                        custom_attrs={"data-pg-counter": "1"},
                    ),
                    rx.el.button(
                        rx.icon("chevron-right", size=13),
                        class_name="pg-nav-btn",
                        custom_attrs={"data-pg-next": "1", "type": "button", "aria-label": "Next photo"},
                    ),
                    align="center",
                    spacing="1",
                    flex_shrink="0",
                ),
                justify="between",
                align="center",
                gap="8px",
                width="100%",
            ),
            spacing="1",
            padding="7px 3px 1px 3px",
            width="100%",
        ),
        width="100%",
        min_width="0",
        overflow="hidden",
        padding="8px",
        border_radius="16px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        custom_attrs={"data-pg-carousel": "1"},
    )


def _award_memory_card() -> rx.Component:
    """Right-bottom panel: interactive 16:9 carousel of Special Memories & Awards (unobstructed image + caption below)."""
    memories = PHOTOGRAPHY_SECTION["memories"]
    first = memories[0]
    total = len(memories)

    return rx.box(
        # Completely unobstructed 16:9 image stage so poster & award text is 100% visible!
        rx.box(
            rx.image(
                src=first["src"],
                alt=first["title"],
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                cursor="pointer",
                class_name="photo-showcase-img",
                custom_attrs={
                    "data-pg-img": "1",
                    "data-cert-trigger": "1",
                    "data-cert-src": first["src"],
                    "data-cert-title": first["title"],
                    "data-cert-issuer": first["caption"],
                },
            ),
            # Hidden data store of all 3 special memories for client-side carousel JS
            rx.box(
                *[
                    rx.box(
                        custom_attrs={
                            "data-pg-item": str(idx),
                            "data-src": m["src"],
                            "data-title": m["title"],
                            "data-caption": m["caption"],
                        }
                    )
                    for idx, m in enumerate(memories)
                ],
                display="none",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 9",
            border_radius="14px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
        ),
        # Caption + Controls cleanly BELOW the image
        rx.vstack(
            rx.flex(
                rx.text(
                    "SPECIAL MEMORIES · AWARDS",
                    font_family=styles.FONT_MONO,
                    font_size="9.5px",
                    font_weight="600",
                    letter_spacing="0.12em",
                    color=styles.ACCENT,
                ),
                rx.hstack(
                    *[
                        rx.el.button(
                            class_name="pg-dot is-active" if idx == 0 else "pg-dot",
                            custom_attrs={
                                "data-pg-dot": str(idx),
                                "type": "button",
                                "aria-label": f"Show memory {idx + 1}",
                            },
                        )
                        for idx in range(total)
                    ],
                    spacing="1",
                    align="center",
                ),
                justify="between",
                align="center",
                wrap="wrap",
                gap="6px",
                width="100%",
            ),
            rx.flex(
                rx.vstack(
                    rx.text(
                        first["title"],
                        font_family=styles.FONT_SANS,
                        font_size="12.5px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        line_height="1.25",
                        white_space="nowrap",
                        overflow="hidden",
                        text_overflow="ellipsis",
                        width="100%",
                        custom_attrs={"data-pg-title": "1"},
                    ),
                    rx.text(
                        first["caption"],
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        color=styles.TEXT_SECONDARY,
                        white_space="nowrap",
                        overflow="hidden",
                        text_overflow="ellipsis",
                        width="100%",
                        custom_attrs={"data-pg-caption": "1"},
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
                        custom_attrs={"data-pg-prev": "1", "type": "button", "aria-label": "Previous memory"},
                    ),
                    rx.text(
                        f"01 / {str(total).zfill(2)}",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        color=styles.TEXT_SECONDARY,
                        white_space="nowrap",
                        custom_attrs={"data-pg-counter": "1"},
                    ),
                    rx.el.button(
                        rx.icon("chevron-right", size=13),
                        class_name="pg-nav-btn",
                        custom_attrs={"data-pg-next": "1", "type": "button", "aria-label": "Next memory"},
                    ),
                    align="center",
                    spacing="1",
                    flex_shrink="0",
                ),
                justify="between",
                align="center",
                gap="8px",
                width="100%",
            ),
            spacing="1",
            padding="7px 3px 1px 3px",
            width="100%",
        ),
        width="100%",
        min_width="0",
        overflow="hidden",
        padding="8px",
        border_radius="16px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        custom_attrs={"data-pg-carousel": "1"},
    )


def photography_subsection() -> rx.Component:
    """Render the Photography subsection inside 08 · BEYOND WORK."""
    data = PHOTOGRAPHY_SECTION
    return rx.vstack(
        rx.vstack(
            rx.text(
                data["kicker"],
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                data["title"],
                as_="h3",
                class_name="heading-balance",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size=rx.breakpoints(initial="24px", sm="28px", md="32px"),
                font_weight="500",
                line_height="1.18",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
                max_width="720px",
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        rx.grid(
            _story_panel(),
            rx.vstack(
                _clicked_gallery_card(),
                _award_memory_card(),
                spacing="3",
                width="100%",
                min_width="0",
            ),
            columns=rx.breakpoints(initial="1", lg="2"),
            gap="20px",
            width="100%",
            min_width="0",
            align_items="stretch",
            class_name="photo-split-grid",
        ),
        id="photography",
        scroll_margin_top="96px",
        spacing="5",
        align="start",
        width="100%",
        min_width="0",
    )


def photography_section() -> rx.Component:
    """Backward-compatible wrapper returning the Photography subsection."""
    return photography_subsection()
