"""Centered floating pill navigation bar with Light/Dark mode toggle and Let's Talk CTA."""

import reflex as rx

from portfolio import styles
from portfolio.data import NAV_ITEMS, PROFILE


def _nav_link(item: dict[str, str]) -> rx.Component:
    section_id = item["href"].lstrip("#")
    return rx.link(
        item["label"],
        href=item["href"],
        class_name="nav-link is-active" if section_id == "home" else "nav-link",
        custom_attrs={"data-nav-section": section_id},
        position="relative",
        z_index="1",
        padding="6px 11px",
        border_radius=styles.RADIUS_PILL,
        font_family=styles.FONT_SANS,
        font_size="13.5px",
        font_weight="500",
        line_height="1.2",
        color=styles.TEXT_SECONDARY,
        text_decoration="none",
        white_space="nowrap",
        transition="color 220ms ease",
        _hover={
            "color": styles.TEXT_PRIMARY,
        },
    )


def _theme_toggle() -> rx.Component:
    return rx.el.button(
        rx.color_mode_cond(
            light=rx.icon("moon", size=16),
            dark=rx.icon("sun", size=16),
        ),
        on_click=rx.toggle_color_mode,
        type="button",
        aria_label="Toggle light or dark theme",
        title="Toggle light or dark theme",
        class_name="btn-press",
        display="inline-flex",
        align_items="center",
        justify_content="center",
        width="34px",
        height="34px",
        flex_shrink="0",
        border_radius=styles.RADIUS_PILL,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        background=styles.BG_SURFACE_INNER,
        color=styles.TEXT_PRIMARY,
        cursor="pointer",
        _hover={"background": styles.BUTTON_SECONDARY_HOVER},
    )


def _lets_talk_cta() -> rx.Component:
    return rx.link(
        rx.flex(
            rx.text(
                "Let's Talk",
                font_family=styles.FONT_SANS,
                font_size="13px",
                font_weight="600",
                letter_spacing="-0.01em",
                line_height="1",
                white_space="nowrap",
            ),
            rx.icon("arrow-right", size=13),
            align="center",
            gap="6px",
        ),
        href="#contact",
        underline="none",
        class_name="nav-cta-btn btn-press",
        custom_attrs={"data-nav-section": "contact"},
        display="inline-flex",
        align_items="center",
        justify_content="center",
        height="34px",
        padding="0 14px",
        flex_shrink="0",
        border_radius=styles.RADIUS_PILL,
        background=styles.ACCENT_SOLID_BG,
        color=styles.ACCENT_SOLID_TEXT,
        text_decoration="none",
        transition=styles.TRANSITION_STANDARD,
        _hover={
            "background": styles.ACCENT_SOLID_HOVER,
            "color": styles.ACCENT_SOLID_TEXT,
        },
    )


def _mobile_menu() -> rx.Component:
    return rx.box(
        rx.menu.root(
            rx.menu.trigger(
                rx.el.button(
                    rx.icon("menu", size=16),
                    type="button",
                    aria_label="Open navigation menu",
                    class_name="btn-press",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    width="34px",
                    height="34px",
                    border_radius=styles.RADIUS_PILL,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    background=styles.BG_SURFACE_INNER,
                    color=styles.TEXT_PRIMARY,
                    cursor="pointer",
                    _hover={"background": styles.BUTTON_SECONDARY_HOVER},
                ),
                as_child=True,
            ),
            rx.menu.content(
                *[
                    rx.menu.item(
                        rx.link(
                            item["label"],
                            href=item["href"],
                            width="100%",
                            text_decoration="none",
                            color="inherit",
                        )
                    )
                    for item in NAV_ITEMS
                ],
                rx.menu.separator(),
                rx.menu.item(
                    rx.link(
                        "Let's Talk",
                        href="#contact",
                        width="100%",
                        text_decoration="none",
                        color="inherit",
                        font_weight="600",
                    )
                ),
                align="end",
            ),
        ),
        display=rx.breakpoints(initial="none", md="inline-flex", lg="none"),
    )


def navbar() -> rx.Component:
    """Render the detached floating pill navbar centered at the top of the viewport."""
    return rx.el.header(
        rx.flex(
            # Brand mark (mobile shows compact avatar + name + status dot; desktop shows avatar only)
            rx.link(
                rx.flex(
                    rx.box(
                        rx.image(
                            src="/photos/navbar_avatar.jpg?v=1",
                            alt=PROFILE["full_name"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            object_position="center top",
                            display="block",
                        ),
                        width=rx.breakpoints(initial="30px", md="34px"),
                        height=rx.breakpoints(initial="30px", md="34px"),
                        flex_shrink="0",
                        border_radius=styles.RADIUS_PILL,
                        overflow="hidden",
                        border="1.5px solid",
                        border_color=styles.ACCENT_BORDER,
                        box_shadow=rx.color_mode_cond(
                            light="0 2px 6px rgba(14, 48, 38, 0.14)",
                            dark="0 2px 8px rgba(0, 0, 0, 0.45)",
                        ),
                    ),
                    rx.flex(
                        rx.text(
                            PROFILE["full_name"],
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            letter_spacing="-0.015em",
                            color=styles.TEXT_PRIMARY,
                            white_space="nowrap",
                        ),
                        rx.box(
                            width="6px",
                            height="6px",
                            border_radius=styles.RADIUS_PILL,
                            background=styles.ACCENT,
                            flex_shrink="0",
                        ),
                        display=rx.breakpoints(initial="inline-flex", md="none"),
                        align="center",
                        gap="6px",
                    ),
                    align="center",
                    gap="8px",
                ),
                href="#home",
                aria_label=PROFILE["full_name"],
                title=PROFILE["full_name"],
                display="inline-flex",
                align_items="center",
                text_decoration="none",
                flex_shrink="0",
            ),
            # Desktop links inside recessed pill track with sliding active indicator
            rx.flex(
                rx.box(
                    class_name="nav-active-pill",
                    custom_attrs={"data-nav-pill": "1", "aria-hidden": "true"},
                ),
                *[_nav_link(item) for item in NAV_ITEMS],
                class_name="nav-track",
                custom_attrs={"data-nav-track": "1"},
                display=rx.breakpoints(initial="none", lg="flex"),
                align="center",
                gap="2px",
                position="relative",
                padding="3px",
                border_radius=styles.RADIUS_PILL,
            ),
            # Subtle desktop divider
            rx.box(
                display=rx.breakpoints(initial="none", lg="block"),
                width="1px",
                height="18px",
                flex_shrink="0",
                background=styles.BORDER_SUBTLE,
            ),
            # Theme toggle, Let's Talk CTA & mobile menu
            rx.flex(
                _theme_toggle(),
                _lets_talk_cta(),
                _mobile_menu(),
                align="center",
                gap="8px",
                flex_shrink="0",
            ),
            align="center",
            justify="between",
            gap=rx.breakpoints(initial="10px", lg="14px"),
            width=rx.breakpoints(initial="100%", lg="fit-content"),
            max_width="1120px",
            margin_x="auto",
            padding="6px 8px 6px 10px",
            border_radius=styles.RADIUS_PILL,
            background=styles.BG_NAV_GLASS,
            backdrop_filter="blur(18px)",
            border="1px solid",
            border_color=styles.BORDER_SURFACE,
            box_shadow=styles.SHADOW_NAV,
            class_name="glass-panel",
            pointer_events="auto",
        ),
        custom_attrs={"data-navbar": "1"},
        position="fixed",
        top="16px",
        left="0",
        right="0",
        z_index="50",
        padding_x="16px",
        pointer_events="none",
    )
