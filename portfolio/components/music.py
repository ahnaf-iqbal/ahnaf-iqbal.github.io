"""Enclosed 09 Music section: left guitar journey story, right 16:9 stage frames & 4-frame filmstrip."""

import reflex as rx

from portfolio import styles
from portfolio.data import MUSIC_SECTION


def _music_tag(label: str) -> rx.Component:
    """Render an uppercase pill tag at the bottom of the Music story card."""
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
    """Left panel: MY JOURNEY & PASSION · Since 2012 narrative + tags."""
    data = MUSIC_SECTION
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
                        font_size="15.5px",
                        line_height="1.9",
                        color=styles.TEXT_SECONDARY,
                    )
                    for para in paragraphs
                ],
                spacing="4",
                align="start",
                width="100%",
                margin_top="12px",
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        rx.flex(
            *[_music_tag(t) for t in data["tags"]],
            wrap="wrap",
            gap="8px",
            margin_top="22px",
            width="100%",
        ),
        direction="column",
        justify="between",
        width="100%",
        height="100%",
        padding=rx.breakpoints(initial="22px", md="30px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _stage_gallery_card() -> rx.Component:
    """Right panel: unobstructed 16:9 carousel + caption below + 4-frame interactive filmstrip."""
    frames = MUSIC_SECTION["frames"]
    first = frames[0]
    total = len(frames)

    return rx.flex(
        rx.box(
            # Unobstructed 16:9 image stage (click to enlarge in global lightbox)
            rx.box(
                rx.image(
                    src=first["src"],
                    alt=first["alt"],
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
                # Hidden data store for client-side carousel JS
                rx.box(
                    *[
                        rx.box(
                            custom_attrs={
                                "data-pg-item": str(idx),
                                "data-src": f["src"],
                                "data-title": f["title"],
                                "data-caption": f["caption"],
                            }
                        )
                        for idx, f in enumerate(frames)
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
            # Caption + Controls cleanly BELOW the image
            rx.vstack(
                rx.flex(
                    rx.text(
                        "DYSTOPIA · SPRING 2016 · CLICK PHOTO TO ENLARGE",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.12em",
                        color=styles.ACCENT,
                    ),
                    rx.hstack(
                        rx.el.button(
                            rx.icon("chevron-left", size=14),
                            class_name="pg-nav-btn",
                            custom_attrs={
                                "data-pg-prev": "1",
                                "type": "button",
                                "aria-label": "Previous performance photo",
                            },
                        ),
                        rx.text(
                            f"01 / {str(total).zfill(2)}",
                            font_family=styles.FONT_MONO,
                            font_size="10.5px",
                            font_weight="600",
                            color=styles.TEXT_SECONDARY,
                            custom_attrs={"data-pg-counter": "1"},
                        ),
                        rx.el.button(
                            rx.icon("chevron-right", size=14),
                            class_name="pg-nav-btn",
                            custom_attrs={
                                "data-pg-next": "1",
                                "type": "button",
                                "aria-label": "Next performance photo",
                            },
                        ),
                        align="center",
                        spacing="2",
                        flex_shrink="0",
                    ),
                    justify="between",
                    align="center",
                    wrap="wrap",
                    gap="8px",
                    width="100%",
                ),
                rx.vstack(
                    rx.text(
                        first["title"],
                        font_family=styles.FONT_SANS,
                        font_size="14px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        line_height="1.3",
                        custom_attrs={"data-pg-title": "1"},
                    ),
                    rx.text(
                        first["caption"],
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        line_height="1.55",
                        color=styles.TEXT_SECONDARY,
                        min_height="34px",
                        custom_attrs={"data-pg-caption": "1"},
                    ),
                    spacing="1",
                    align="start",
                    width="100%",
                ),
                spacing="2",
                padding="14px 4px 12px 4px",
                width="100%",
            ),
            width="100%",
        ),
        # 4-frame chronological thumbnail strip (wired directly to data-pg-dot)
        rx.grid(
            *[
                rx.el.button(
                    rx.image(
                        src=f["src"],
                        alt=f["title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                    ),
                    class_name="music-thumb-btn is-active" if idx == 0 else "music-thumb-btn",
                    style={"aspectRatio": "16 / 9", "width": "100%"},
                    custom_attrs={
                        "data-pg-dot": str(idx),
                        "type": "button",
                        "aria-label": f"Show frame {idx + 1}: {f['title']}",
                    },
                )
                for idx, f in enumerate(frames)
            ],
            columns="4",
            gap="8px",
            width="100%",
            padding_top="8px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        direction="column",
        justify="between",
        width="100%",
        height="100%",
        padding="14px",
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        custom_attrs={"data-pg-carousel": "1"},
    )


def music_subsection() -> rx.Component:
    """Render the Music subsection inside 08 · BEYOND WORK."""
    data = MUSIC_SECTION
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
            _stage_gallery_card(),
            columns=rx.breakpoints(initial="1", lg="2"),
            gap="22px",
            width="100%",
            align_items="stretch",
            class_name="music-split-grid",
        ),
        id="music",
        scroll_margin_top="96px",
        spacing="5",
        align="start",
        width="100%",
        padding_top="32px",
        border_top="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def music_section() -> rx.Component:
    """Backward-compatible wrapper returning the Music subsection."""
    return music_subsection()
