"""Mobile-only (<768px) Floating Glass Bottom Navigation Dock, Section Drawer, and KPI Sheet."""

import reflex as rx

from portfolio import styles
from portfolio.data import CONTACT, MOBILE_DRAWER_SECTIONS, PROFILE


def _dock_link(href: str, icon_name: str, label: str, group: str, active: bool = False) -> rx.Component:
    return rx.link(
        rx.el.span(
            rx.icon(icon_name, size=19),
            class_name="mobile-dock-icon",
        ),
        rx.el.span(class_name="mobile-dock-dot", custom_attrs={"aria-hidden": "true"}),
        href=href,
        underline="none",
        aria_label=label,
        title=label,
        class_name="mobile-dock-item is-active" if active else "mobile-dock-item",
        custom_attrs={"data-dock-group": group},
    )


def mobile_dock() -> rx.Component:
    """Render the floating bottom dock, slide-up Section Drawer, and KPI Detail Sheet (<768px)."""
    dock = rx.el.nav(
        _dock_link("#home", "house", "Home", "home", active=True),
        _dock_link("#experience", "briefcase", "Experience", "experience"),
        _dock_link("#projects", "layers", "Projects", "projects"),
        rx.el.button(
            rx.el.span(
                rx.icon("layout-grid", size=19),
                class_name="mobile-dock-icon",
            ),
            rx.el.span(class_name="mobile-dock-dot", custom_attrs={"aria-hidden": "true"}),
            type="button",
            aria_label="Open sections drawer",
            title="All sections",
            class_name="mobile-dock-item",
            custom_attrs={
                "data-dock-drawer-toggle": "1",
                "aria-expanded": "false",
            },
        ),
        aria_label="Mobile bottom navigation",
        class_name="mobile-bottom-dock",
        custom_attrs={"data-mobile-dock": "1"},
    )

    section_drawer = rx.box(
        rx.box(
            # Drag bar handle
            rx.box(class_name="mobile-sheet-handle", custom_attrs={"aria-hidden": "true"}),
            # Drawer header
            rx.flex(
                rx.vstack(
                    rx.text(
                        "QUICK JUMP",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    rx.text(
                        "Navigate Portfolio",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size="22px",
                        font_weight="500",
                        line_height="1.15",
                        color=styles.TEXT_PRIMARY,
                    ),
                    spacing="0",
                    align="start",
                ),
                rx.el.button(
                    rx.icon("x", size=16),
                    type="button",
                    aria_label="Close sections drawer",
                    class_name="mobile-sheet-close",
                    custom_attrs={"data-dock-drawer-close": "1"},
                ),
                justify="between",
                align="center",
                width="100%",
                padding_bottom="12px",
                border_bottom="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            # 01–08 Jump grid
            rx.grid(
                *[
                    rx.link(
                        rx.text(
                            item["num"],
                            font_family=styles.FONT_MONO,
                            font_size="10.5px",
                            font_weight="600",
                            color=styles.ACCENT,
                        ),
                        rx.text(
                            item["label"],
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            color=styles.TEXT_PRIMARY,
                            white_space="nowrap",
                            overflow="hidden",
                            text_overflow="ellipsis",
                        ),
                        href=item["href"],
                        underline="none",
                        class_name="mobile-drawer-link btn-press",
                        custom_attrs={
                            "data-drawer-link": "1",
                            "data-drawer-section": item["href"].lstrip("#"),
                        },
                    )
                    for item in MOBILE_DRAWER_SECTIONS
                ],
                columns="2",
                gap="8px",
                width="100%",
                padding_y="14px",
            ),
            # Bottom quick CTA + Direct links
            rx.flex(
                rx.link(
                    rx.flex(
                        rx.text(
                            "Let's Talk",
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                        ),
                        rx.icon("arrow-right", size=15),
                        align="center",
                        justify="center",
                        gap="6px",
                    ),
                    href="#contact",
                    underline="none",
                    class_name="btn-press",
                    custom_attrs={"data-drawer-link": "1"},
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    width="100%",
                    height="42px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT_SOLID_BG,
                    color=styles.ACCENT_SOLID_TEXT,
                ),
                rx.flex(
                    rx.link(
                        "GitHub",
                        href=PROFILE["github_url"],
                        is_external=True,
                        underline="none",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_SECONDARY,
                    ),
                    rx.text("·", color=styles.TEXT_MUTED),
                    rx.link(
                        "LinkedIn",
                        href=PROFILE["linkedin_url"],
                        is_external=True,
                        underline="none",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_SECONDARY,
                    ),
                    rx.text("·", color=styles.TEXT_MUTED),
                    rx.link(
                        "Email",
                        href=f"mailto:{PROFILE['email']}",
                        underline="none",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_SECONDARY,
                    ),
                    rx.text("·", color=styles.TEXT_MUTED),
                    rx.link(
                        "CV",
                        href=CONTACT["cv_url"],
                        is_external=True,
                        underline="none",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        font_weight="600",
                        color=styles.ACCENT,
                    ),
                    align="center",
                    justify="center",
                    gap="10px",
                    width="100%",
                    padding_top="8px",
                ),
                direction="column",
                width="100%",
            ),
            class_name="mobile-sheet-panel",
            custom_attrs={"data-sheet-panel": "1"},
        ),
        class_name="mobile-sheet-backdrop",
        custom_attrs={
            "data-dock-drawer": "1",
            "role": "dialog",
            "aria-modal": "true",
            "aria-label": "Navigate portfolio sections",
            "aria-hidden": "true",
        },
    )

    kpi_sheet = rx.box(
        rx.box(
            rx.box(class_name="mobile-sheet-handle", custom_attrs={"aria-hidden": "true"}),
            rx.flex(
                rx.vstack(
                    rx.text(
                        "",
                        font_family=styles.FONT_MONO,
                        font_size="10.5px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                        custom_attrs={"data-kpi-modal-label": "1"},
                    ),
                    rx.text(
                        "",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size="40px",
                        font_weight="500",
                        line_height="1.05",
                        color=styles.TEXT_PRIMARY,
                        custom_attrs={"data-kpi-modal-value": "1"},
                    ),
                    spacing="1",
                    align="start",
                ),
                rx.el.button(
                    rx.icon("x", size=16),
                    type="button",
                    aria_label="Close metric detail",
                    class_name="mobile-sheet-close",
                    custom_attrs={"data-kpi-modal-close": "1"},
                ),
                justify="between",
                align="start",
                width="100%",
                padding_bottom="12px",
                border_bottom="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            rx.text(
                "",
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size="14.5px",
                line_height="1.65",
                color=styles.TEXT_SECONDARY,
                padding_top="14px",
                padding_bottom="6px",
                custom_attrs={"data-kpi-modal-desc": "1"},
            ),
            class_name="mobile-sheet-panel",
            custom_attrs={"data-sheet-panel": "1"},
        ),
        class_name="mobile-sheet-backdrop",
        custom_attrs={
            "data-kpi-modal": "1",
            "role": "dialog",
            "aria-modal": "true",
            "aria-label": "Metric details",
            "aria-hidden": "true",
        },
    )

    return rx.fragment(dock, section_drawer, kpi_sheet)
