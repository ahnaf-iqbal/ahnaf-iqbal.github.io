"""Enclosed Skills (2-col asymmetric) and Certifications (3-col editorial + lightbox) sections."""

import reflex as rx

from portfolio import styles
from portfolio.data import (
    CERTIFICATION_TABS,
    CERTIFICATIONS,
    CERTIFICATIONS_HEADER,
    SKILL_CATEGORIES,
    SKILLS_HEADER,
    WORKING_PRINCIPLES,
)


def _section_header(kicker: str, title: str, subtitle: str) -> rx.Component:
    """Shared glowing-beacon editorial header matching 01 Experience & 03 Education."""
    return rx.vstack(
        rx.vstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 7px rgba(13, 148, 136, 0.14)",
                    dark="0 0 0 8px rgba(45, 212, 191, 0.14)",
                ),
                margin_left="6px",
                margin_bottom="6px",
            ),
            rx.text(
                kicker,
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
            title,
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="30px", sm="36px", md="42px"),
            font_weight="500",
            line_height="1.15",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
            max_width="720px",
        ),
        rx.text(
            subtitle,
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


def _skill_pill(skill: str) -> rx.Component:
    """Render a Nahid-inspired uppercase rounded-full skill pill."""
    return rx.box(
        rx.text(
            skill.upper(),
            font_family=styles.FONT_MONO,
            font_size="11px",
            font_weight="500",
            letter_spacing="0.1em",
            color=styles.TEXT_SECONDARY,
        ),
        padding="5px 12px",
        border_radius=styles.RADIUS_PILL,
        background=styles.BG_SURFACE,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        display="inline-flex",
        align_items="center",
    )


def _skill_category_card(category: dict) -> rx.Component:
    """Render one domain skill category card."""
    return rx.box(
        rx.text(
            category["label"],
            font_family=styles.FONT_SANS,
            font_size="11.5px",
            font_weight="600",
            letter_spacing="0.2em",
            color=styles.ACCENT,
        ),
        rx.text(
            category["summary"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="14.5px",
            line_height="1.7",
            color=styles.TEXT_SECONDARY,
            margin_top="12px",
            max_width="560px",
        ),
        rx.flex(
            *[_skill_pill(s) for s in category["skills"]],
            wrap="wrap",
            gap="8px",
            margin_top="20px",
        ),
        width="100%",
        padding=rx.breakpoints(initial="22px", md="28px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _working_principles_card() -> rx.Component:
    """Render the right-column companion Working Principles card."""
    return rx.box(
        rx.text(
            "WORKING PRINCIPLES",
            font_family=styles.FONT_SANS,
            font_size="11.5px",
            font_weight="600",
            letter_spacing="0.2em",
            color=styles.ACCENT,
        ),
        rx.vstack(
            *[
                rx.vstack(
                    rx.text(
                        principle["title"],
                        font_family=styles.FONT_SANS,
                        font_size="15.5px",
                        font_weight="600",
                        line_height="1.35",
                        color=styles.TEXT_PRIMARY,
                    ),
                    rx.text(
                        principle["body"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="14px",
                        line_height="1.65",
                        color=styles.TEXT_SECONDARY,
                    ),
                    spacing="2",
                    align="start",
                    width="100%",
                    padding_top="0px" if idx == 0 else "20px",
                    border_top="none"
                    if idx == 0
                    else rx.color_mode_cond(
                        light="1px solid rgba(198, 200, 193, 0.72)",
                        dark="1px solid rgba(255, 255, 255, 0.09)",
                    ),
                )
                for idx, principle in enumerate(WORKING_PRINCIPLES)
            ],
            spacing="5",
            align="start",
            width="100%",
            margin_top="22px",
        ),
        width="100%",
        padding=rx.breakpoints(initial="22px", md="28px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        align_self="start",
    )


def _subsection_jump_pill(code: str, label: str, href: str) -> rx.Component:
    return rx.link(
        rx.hstack(
            rx.text(
                code,
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                color=styles.ACCENT,
            ),
            rx.text(
                label,
                font_family=styles.FONT_SANS,
                font_size="12.5px",
                font_weight="500",
                color=styles.TEXT_SECONDARY,
            ),
            align="center",
            spacing="2",
        ),
        href=href,
        underline="none",
        padding="6px 13px",
        border_radius=styles.RADIUS_PILL,
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        class_name="btn-press",
        _hover={"border_color": styles.BORDER_STRONG},
    )


_CERT_CAT_SHORT: dict[str, tuple[str, str]] = {
    "technical": ("AI & Tech", "AI & TECHNICAL"),
    "honors": ("Awards", "HONORS & AWARDS"),
    "leadership": ("Leadership", "LEADERSHIP"),
    "career": ("Workshops", "CAREER & WORKSHOPS"),
}


def _mobile_cert_card(cert: dict, idx: int) -> rx.Component:
    """Render one crisp 84%-width swipeable certificate card for mobile (<768px)."""
    cat = cert["category"]
    _, badge_label = _CERT_CAT_SHORT.get(cat, ("Other", "CERTIFIED"))
    trigger_attrs = {
        "data-cert-trigger": "1",
        "data-cert-src": cert["image"],
        "data-cert-title": cert["title"],
        "data-cert-issuer": f"{cert['issuer']} · {cert['year']}",
    }

    return rx.vstack(
        # Real certificate 16:10 thumbnail preview (tap to open full-res lightbox)
        rx.box(
            rx.image(
                src=cert["image"],
                alt=f"{cert['title']} — {cert['issuer']}",
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                loading="eager" if idx < 2 else "lazy",
            ),
            rx.flex(
                rx.icon("award", size=11, color="#34D399"),
                rx.text(
                    badge_label,
                    font_family=styles.FONT_MONO,
                    font_size="9px",
                    font_weight="600",
                    letter_spacing="0.08em",
                    color="#F8FAFC",
                    white_space="nowrap",
                ),
                align="center",
                gap="5px",
                class_name="mob-proj-media-badge",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 10",
            border_radius="13px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
            cursor="pointer",
            custom_attrs=trigger_attrs,
        ),
        # Issuer + Year kicker
        rx.flex(
            rx.text(
                cert["issuer"],
                font_family=styles.FONT_MONO,
                font_size="10px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.ACCENT,
                white_space="nowrap",
                overflow="hidden",
                text_overflow="ellipsis",
            ),
            rx.text(
                cert["year"],
                font_family=styles.FONT_MONO,
                font_size="10px",
                color=styles.TEXT_MUTED,
                flex_shrink="0",
            ),
            justify="between",
            align="center",
            gap="8px",
            width="100%",
        ),
        # Title & description
        rx.vstack(
            rx.heading(
                cert["title"],
                as_="h4",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size="19px",
                font_weight="500",
                line_height="1.2",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                cert["description"],
                class_name="mob-cert-desc",
                font_family=styles.FONT_SANS,
                font_size="12.5px",
                line_height="1.52",
                color=styles.TEXT_SECONDARY,
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        # Solid accent View Certificate CTA pill
        rx.el.button(
            rx.flex(
                rx.text("View Certificate", font_size="12.5px", font_weight="600"),
                rx.icon("arrow-up-right", size=13),
                align="center",
                gap="5px",
            ),
            type="button",
            class_name="mob-proj-primary-btn btn-press",
            style={"flex": "0 0 auto", "marginTop": "auto", "padding": "0 16px"},
            custom_attrs=trigger_attrs,
        ),
        spacing="3",
        align="start",
        class_name="mob-proj-card mob-cert-card",
        custom_attrs={
            "data-mob-cert-card": str(idx),
            "data-mob-cert-cat": cat,
        },
    )


def _mobile_certifications_view(counts: dict[str, int], total_certs: int) -> rx.Component:
    """Mobile (<768px) Certifications Vault: keeps editorial lines + scrollable chips + 84% swipe deck."""
    chips = [("all", f"All ({total_certs})")] + [
        (tab["id"], f"{_CERT_CAT_SHORT[tab['id']][0]} ({counts[tab['id']]})")
        for tab in CERTIFICATION_TABS
    ]

    return rx.vstack(
        rx.vstack(
            rx.text(
                f"CERTIFICATIONS & RECOGNITION · {total_certs}",
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.ACCENT,
            ),
            rx.heading(
                CERTIFICATIONS_HEADER["title"],
                as_="h3",
                class_name="heading-balance",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size="26px",
                font_weight="500",
                line_height="1.15",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                CERTIFICATIONS_HEADER["subtitle"],
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size="13.5px",
                line_height="1.58",
                color=styles.TEXT_SECONDARY,
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        # Scrollable single-row filter pills
        rx.flex(
            *[
                rx.el.button(
                    label,
                    type="button",
                    class_name="mob-filter-chip is-active" if idx == 0 else "mob-filter-chip",
                    custom_attrs={"data-mob-cert-filter": cid},
                )
                for idx, (cid, label) in enumerate(chips)
            ],
            class_name="mob-filter-bar",
            width="100%",
        ),
        rx.el.div(
            rx.el.span("←", aria_hidden="true"),
            rx.el.span("TAP TO SWITCH"),
            rx.el.span("→", aria_hidden="true"),
            class_name="mob-switch-hint",
        ),
        # 84%-width horizontal snap-carousel
        rx.box(
            *[_mobile_cert_card(cert, idx) for idx, cert in enumerate(CERTIFICATIONS)],
            class_name="mob-proj-track",
            custom_attrs={"data-mob-cert-track": "1"},
        ),
        # Live pagination counter
        rx.flex(
            rx.text(
                f"01 / {str(total_certs).zfill(2)}",
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="600",
                color=styles.ACCENT,
                custom_attrs={"data-mob-cert-counter": "1"},
            ),
            rx.text(
                "·  Swipe to browse certificates",
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                color=styles.TEXT_MUTED,
            ),
            align="center",
            justify="center",
            gap="8px",
            width="100%",
        ),
        spacing="3",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
        custom_attrs={"data-mob-certs": "1"},
    )


def _certifications_subsection() -> rx.Component:
    """Render Certifications & Recognition as Subsection 02 inside 05 · SKILLS & CERTIFICATIONS."""
    counts = {
        tab["id"]: sum(1 for c in CERTIFICATIONS if c["category"] == tab["id"])
        for tab in CERTIFICATION_TABS
    }
    total_certs = len(CERTIFICATIONS)
    return rx.box(
        _mobile_certifications_view(counts, total_certs),
        rx.vstack(
            rx.flex(
                rx.vstack(
                    rx.text(
                        CERTIFICATIONS_HEADER["kicker"],
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    rx.heading(
                        CERTIFICATIONS_HEADER["title"],
                        as_="h3",
                        class_name="heading-balance",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size=rx.breakpoints(initial="24px", md="32px"),
                        font_weight="500",
                        line_height="1.15",
                        letter_spacing="-0.02em",
                        color=styles.TEXT_PRIMARY,
                    ),
                    rx.text(
                        CERTIFICATIONS_HEADER["subtitle"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="14.5px",
                        line_height="1.65",
                        color=styles.TEXT_SECONDARY,
                        max_width="600px",
                    ),
                    spacing="2",
                    align="start",
                    flex="1",
                    min_width="260px",
                ),
                _cert_total_stat_card(total_certs),
                justify="between",
                align=rx.breakpoints(initial="start", md="end"),
                wrap="wrap",
                gap="24px",
                width="100%",
            ),
            # Category filter tabs
            rx.flex(
                *[
                    _cert_filter_tab(tab, counts[tab["id"]], idx == 0)
                    for idx, tab in enumerate(CERTIFICATION_TABS)
                ],
                wrap="wrap",
                gap="8px",
                width="100%",
            ),
            rx.grid(
                *[_certification_card(cert) for cert in CERTIFICATIONS],
                columns=rx.breakpoints(initial="1", md="2", lg="3"),
                gap="20px",
                width="100%",
                align_items="start",
            ),
            spacing="6",
            align="start",
            width="100%",
            display=rx.breakpoints(initial="none", md="flex"),
        ),
        id="certifications",
        scroll_margin_top="96px",
        width="100%",
    )


_SKILL_ICONS: dict[str, str] = {
    "Python": "code-xml",
    "PyTorch": "flame",
    "DINOv2": "brain",
    "Computer Vision": "eye",
    "Semantic Segmentation": "layers",
    "Scikit-Learn": "bar-chart-3",
    "Pandas": "table-2",
    "MLOps": "workflow",
    "Generative AI": "sparkles",
    "Roboflow": "scan",
    "Reflex": "zap",
    "Next.js": "globe",
    "MongoDB": "database",
    "Java": "coffee",
    "C": "terminal",
    "Verilog HDL": "circuit-board",
    "Arduino / IoT": "cpu",
    "PyOpenGL": "box",
    "Git & GitHub": "git-branch",
    "Vercel": "triangle",
    "Rapid Prototyping": "wrench",
    "FMCG R&D": "flask-conical",
    "Technical Writing": "file-text",
    "Product Demos": "clapperboard",
    "Teaching & Mentorship": "graduation-cap",
    "Content Strategy": "megaphone",
    "Event Operations": "calendar",
    "Photojournalism": "camera",
}

_MOBILE_STACK_META: list[dict] = [
    {
        "tab": "AI, ML & Vision",
        "applied_label": "Applied in:",
        "applied_links": [
            ("WasteRefine", "#projects", {"data-mob-proj-jump": "wasterefine"}),
            ("StockWatch", "#projects", {"data-mob-proj-jump": "stockwatch"}),
            ("Student Analysis", "#projects", {"data-mob-proj-jump": "student-performance"}),
        ],
    },
    {
        "tab": "Software & HW",
        "applied_label": "Applied in:",
        "applied_links": [
            ("CareHub", "#projects", {"data-mob-proj-jump": "carehub"}),
            ("Smart Car IoT", "#projects", {"data-mob-proj-jump": "smart-car-rental"}),
            ("Highway Surfer", "#projects", {"data-mob-proj-jump": "highway-surfer"}),
        ],
    },
    {
        "tab": "R&D & Strategy",
        "applied_label": "Applied in:",
        "applied_links": [
            ("Fragrance Rig", "#projects", {"data-mob-proj-jump": "unilever-fragrance-apparatus"}),
            ("GenAI Pack", "#projects", {"data-mob-proj-jump": "unilever-genai-packaging"}),
            ("Shelf Audit", "#projects", {"data-mob-proj-jump": "unilever-retail-shelf-audit"}),
        ],
    },
]


def _mobile_skill_chip(skill: str) -> rx.Component:
    icon_name = _SKILL_ICONS.get(skill, "sparkles")
    return rx.flex(
        rx.icon(icon_name, size=13, color=styles.ACCENT),
        rx.text(
            skill,
            font_family=styles.FONT_SANS,
            font_size="12.5px",
            font_weight="500",
            color=styles.TEXT_PRIMARY,
            white_space="nowrap",
        ),
        align="center",
        gap="6px",
        class_name="mob-skill-chip",
    )


def _mobile_applied_bar(label: str, links: list[tuple]) -> rx.Component:
    """Render the Applied-in footer. Each link is (name, href) or (name, href, jump_attrs)."""
    items: list[rx.Component] = [
        rx.text(
            label,
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            color=styles.TEXT_MUTED,
            white_space="nowrap",
        )
    ]
    for l_idx, link in enumerate(links):
        name, href = link[0], link[1]
        jump_attrs = link[2] if len(link) > 2 else {}
        if l_idx > 0:
            items.append(rx.text("·", color=styles.TEXT_MUTED, font_size="11px"))
        items.append(
            rx.link(
                rx.flex(
                    rx.text(
                        name,
                        font_family=styles.FONT_SANS,
                        font_size="11.5px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        white_space="nowrap",
                    ),
                    rx.icon("arrow-up-right", size=12, color=styles.ACCENT),
                    align="center",
                    gap="2px",
                ),
                href=href,
                underline="none",
                custom_attrs=jump_attrs,
            )
        )

    return rx.flex(
        *items,
        align="center",
        wrap="wrap",
        gap="7px",
        width="100%",
        class_name="mob-stack-applied-bar",
    )


def _mobile_technical_stack_view() -> rx.Component:
    """Compact mobile Technical Stack (<768px): 4 tabbed pills + icon chips + Applied-in bar."""
    tab_labels = [m["tab"] for m in _MOBILE_STACK_META] + ["Working Principles"]

    skill_panes = []
    for idx, cat in enumerate(SKILL_CATEGORIES):
        meta = _MOBILE_STACK_META[idx]
        skill_panes.append(
            rx.vstack(
                rx.vstack(
                    rx.text(
                        cat["label"],
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.14em",
                        color=styles.ACCENT,
                    ),
                    rx.text(
                        cat["summary"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="13px",
                        line_height="1.58",
                        color=styles.TEXT_SECONDARY,
                    ),
                    rx.flex(
                        *[_mobile_skill_chip(s) for s in cat["skills"]],
                        wrap="wrap",
                        gap="8px",
                        width="100%",
                        padding_top="6px",
                    ),
                    spacing="2",
                    align="start",
                    width="100%",
                    padding="16px",
                ),
                _mobile_applied_bar(meta["applied_label"], meta["applied_links"]),
                spacing="0",
                align="start",
                width="100%",
                class_name="mob-tab-pane mob-stack-card is-active" if idx == 0 else "mob-tab-pane mob-stack-card",
                custom_attrs={"data-mob-tab-pane": str(idx)},
            )
        )

    principles_pane = rx.vstack(
        rx.vstack(
            rx.text(
                "WORKING PRINCIPLES",
                font_family=styles.FONT_MONO,
                font_size="10px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.ACCENT,
            ),
            rx.vstack(
                *[
                    rx.vstack(
                        rx.flex(
                            rx.text(
                                f"0{p_idx + 1}",
                                font_family=styles.FONT_MONO,
                                font_size="10.5px",
                                font_weight="600",
                                color=styles.ACCENT,
                            ),
                            rx.text(
                                p["title"],
                                font_family=styles.FONT_SANS,
                                font_size="14px",
                                font_weight="600",
                                color=styles.TEXT_PRIMARY,
                            ),
                            align="center",
                            gap="7px",
                        ),
                        rx.text(
                            p["body"],
                            font_family=styles.FONT_SANS,
                            font_size="12.5px",
                            line_height="1.55",
                            color=styles.TEXT_SECONDARY,
                        ),
                        spacing="1",
                        align="start",
                        width="100%",
                        padding_top="0px" if p_idx == 0 else "11px",
                        border_top="none"
                        if p_idx == 0
                        else rx.color_mode_cond(
                            light="1px solid rgba(198, 200, 193, 0.65)",
                            dark="1px solid rgba(255, 255, 255, 0.08)",
                        ),
                    )
                    for p_idx, p in enumerate(WORKING_PRINCIPLES)
                ],
                spacing="3",
                align="start",
                width="100%",
                padding_top="4px",
            ),
            spacing="2",
            align="start",
            width="100%",
            padding="16px",
        ),
        _mobile_applied_bar(
            "Practiced at:",
            [
                ("Unilever R&D", "#experience", {"data-mob-exp-tab": "0"}),
                ("BRACU TA", "#experience", {"data-mob-exp-tab": "1"}),
            ],
        ),
        spacing="0",
        align="start",
        width="100%",
        class_name="mob-tab-pane mob-stack-card",
        custom_attrs={"data-mob-tab-pane": "3"},
    )

    return rx.vstack(
        rx.vstack(
            rx.text(
                "05 · SKILLS & CREDENTIALS",
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                "Technical Stack",
                as_="h2",
                font_family=styles.FONT_SANS,
                font_size="27px",
                font_weight="700",
                line_height="1.12",
                letter_spacing="-0.025em",
                color=styles.TEXT_PRIMARY,
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        # 4 scrollable pill tabs
        rx.flex(
            *[
                rx.el.button(
                    label,
                    type="button",
                    class_name="mob-filter-chip is-active" if idx == 0 else "mob-filter-chip",
                    custom_attrs={"data-mob-tab-btn": str(idx)},
                )
                for idx, label in enumerate(tab_labels)
            ],
            class_name="mob-filter-bar",
            width="100%",
        ),
        rx.el.div(
            rx.el.span("←", aria_hidden="true"),
            rx.el.span("TAP TO SWITCH"),
            rx.el.span("→", aria_hidden="true"),
            class_name="mob-switch-hint",
        ),
        # Single active card at a time
        rx.box(
            *skill_panes,
            principles_pane,
            width="100%",
        ),
        spacing="3",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
        custom_attrs={"data-mob-tab-group": "skills"},
    )


def skills_section() -> rx.Component:
    """Render the unified 05 · SKILLS & CERTIFICATIONS enclosed section."""
    return rx.el.section(
        rx.box(
            rx.vstack(
                # Mobile compact 4-tab Technical Stack (< 768px)
                _mobile_technical_stack_view(),
                # Desktop header + full 2-column Technical Stack & Working Principles (>= 768px)
                rx.vstack(
                    rx.flex(
                        rx.box(
                            _section_header(
                                SKILLS_HEADER["kicker"],
                                SKILLS_HEADER["title"],
                                SKILLS_HEADER["subtitle"],
                            ),
                            flex="1",
                            min_width="260px",
                        ),
                        rx.hstack(
                            _subsection_jump_pill("01", "Technical Stack", "#skills-stack"),
                            _subsection_jump_pill("02", "Certifications", "#certifications"),
                            spacing="2",
                            flex_wrap="wrap",
                        ),
                        justify="between",
                        align=rx.breakpoints(initial="start", md="end"),
                        wrap="wrap",
                        gap="18px",
                        width="100%",
                    ),
                    # Subsection 01: Technical Stack & Working Principles
                    rx.vstack(
                        rx.text(
                            "01 / TECHNICAL STACK & PRINCIPLES",
                            font_family=styles.FONT_MONO,
                            font_size="11px",
                            font_weight="600",
                            letter_spacing="0.16em",
                            color=styles.ACCENT,
                        ),
                        rx.grid(
                            rx.vstack(
                                *[_skill_category_card(cat) for cat in SKILL_CATEGORIES],
                                spacing="5",
                                width="100%",
                            ),
                            _working_principles_card(),
                            columns=rx.breakpoints(initial="1", lg="2"),
                            gap="24px",
                            width="100%",
                            align_items="start",
                            class_name="skills-split-grid",
                        ),
                        id="skills-stack",
                        scroll_margin_top="96px",
                        spacing="4",
                        align="start",
                        width="100%",
                    ),
                    spacing="7",
                    align="start",
                    width="100%",
                    display=rx.breakpoints(initial="none", md="flex"),
                ),
                # Clean hairline divider between Skills and Certifications
                rx.box(
                    width="100%",
                    height="1px",
                    background=styles.BORDER_SUBTLE,
                    margin_y="4px",
                ),
                # Subsection 02: Certifications & Recognition
                _certifications_subsection(),
                spacing="6",
                align="start",
                width="100%",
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
        _cert_lightbox_modal(),
        id="skills",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
        custom_attrs={"data-cert-section": "1"},
    )


def _certification_card(cert: dict) -> rx.Component:
    """Render one 3-col editorial certification card with clickable thumbnail preview."""
    cat = cert["category"]
    card_classes = ["cert-card"]
    if cat != "technical":
        card_classes.append("is-collapsed")

    attrs = {
        "data-cert-trigger": "1",
        "data-cert-cat": cat,
        "data-cert-src": cert["image"],
        "data-cert-title": cert["title"],
        "data-cert-issuer": f"{cert['issuer']} · {cert['year']}",
        "role": "button",
        "tabIndex": "0",
    }

    return rx.box(
        # Crisp 16:11 thumbnail preview of the real certificate image
        rx.box(
            rx.image(
                src=cert["image"],
                alt=f"{cert['title']} certificate — {cert['issuer']}",
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                class_name="cert-thumb-img",
            ),
            rx.box(
                rx.hstack(
                    rx.icon("maximize-2", size=12),
                    rx.text(
                        "View",
                        font_family=styles.FONT_MONO,
                        font_size="10.5px",
                        font_weight="600",
                    ),
                    align="center",
                    spacing="1",
                ),
                position="absolute",
                right="10px",
                bottom="10px",
                padding="4px 9px",
                border_radius=styles.RADIUS_PILL,
                background="rgba(10, 15, 28, 0.78)",
                color="#F8FAFC",
                border="1px solid rgba(255, 255, 255, 0.18)",
                class_name="cert-view-pill",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 11",
            border_radius="12px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background=styles.BG_SURFACE,
        ),
        # Nahid-style 3-part editorial text hierarchy
        rx.flex(
            rx.text(
                cert["issuer"],
                font_family=styles.FONT_SANS,
                font_size="11px",
                font_weight="600",
                letter_spacing="0.18em",
                color=styles.ACCENT,
            ),
            rx.text(
                cert["year"],
                font_family=styles.FONT_MONO,
                font_size="11px",
                color=styles.TEXT_MUTED,
            ),
            justify="between",
            align="center",
            width="100%",
            margin_top="16px",
        ),
        rx.heading(
            cert["title"],
            as_="h3",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="20px", md="21px"),
            font_weight="500",
            line_height="1.25",
            color=styles.TEXT_PRIMARY,
            margin_top="8px",
        ),
        rx.text(
            cert["description"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            line_height="1.65",
            color=styles.TEXT_SECONDARY,
            margin_top="10px",
        ),
        width="100%",
        padding="18px",
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        cursor="pointer",
        class_name=" ".join(card_classes),
        custom_attrs=attrs,
    )


def _cert_lightbox_modal() -> rx.Component:
    """Render the 100% client-side full-resolution certificate lightbox modal."""
    return rx.box(
        rx.box(
            # Header bar with issuer/title + close button
            rx.flex(
                rx.vstack(
                    rx.text(
                        "",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        font_weight="600",
                        letter_spacing="0.14em",
                        color=styles.ACCENT,
                        custom_attrs={"data-cert-modal-issuer": "1"},
                    ),
                    rx.text(
                        "",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size=rx.breakpoints(initial="18px", md="22px"),
                        font_weight="500",
                        color="#F8FAFC",
                        custom_attrs={"data-cert-modal-title": "1"},
                    ),
                    spacing="1",
                    align="start",
                ),
                rx.el.button(
                    rx.icon("x", size=18),
                    custom_attrs={
                        "data-cert-modal-close": "1",
                        "type": "button",
                        "aria-label": "Close certificate preview",
                    },
                    width="36px",
                    height="36px",
                    border_radius=styles.RADIUS_PILL,
                    background="rgba(255, 255, 255, 0.08)",
                    border="1px solid rgba(255, 255, 255, 0.16)",
                    color="#F8FAFC",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    cursor="pointer",
                    flex_shrink="0",
                ),
                justify="between",
                align="center",
                gap="16px",
                width="100%",
                padding_bottom="14px",
            ),
            # Full-res certificate image
            rx.box(
                rx.image(
                    src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7",
                    alt="Certificate preview",
                    width="100%",
                    max_height="76vh",
                    object_fit="contain",
                    display="block",
                    border_radius="12px",
                    custom_attrs={"data-cert-modal-img": "1"},
                ),
                width="100%",
                border_radius="14px",
                overflow="hidden",
                background="#090D16",
                border="1px solid rgba(255, 255, 255, 0.1)",
            ),
            width="100%",
            max_width="920px",
            padding=rx.breakpoints(initial="16px", md="22px"),
            border_radius="22px",
            background="#0F1524",
            border="1px solid rgba(255, 255, 255, 0.14)",
            box_shadow="0 28px 80px rgba(0, 0, 0, 0.65)",
            custom_attrs={"data-cert-modal-dialog": "1"},
        ),
        class_name="cert-lightbox",
        custom_attrs={
            "data-cert-lightbox": "1",
            "aria-hidden": "true",
        },
    )


def _cert_filter_tab(tab: dict, count: int, is_first: bool) -> rx.Component:
    """Render a category filter pill tab for Certifications & Recognition."""
    return rx.el.button(
        rx.text(
            tab["label"],
            font_family=styles.FONT_SANS,
            font_size="13px",
            font_weight="600",
        ),
        rx.text(
            str(count),
            font_family=styles.FONT_MONO,
            font_size="11px",
            class_name="cert-tab-count",
        ),
        class_name="cert-filter-tab is-active" if is_first else "cert-filter-tab",
        custom_attrs={
            "data-cert-tab": tab["id"],
            "type": "button",
            "aria-pressed": "true" if is_first else "false",
        },
        display="inline-flex",
        align_items="center",
        gap="8px",
        padding="7px 14px",
        border_radius=styles.RADIUS_PILL,
        cursor="pointer",
    )


def _cert_total_stat_card(total: int) -> rx.Component:
    """Render the right-side total certifications summary card in the 07 section header."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    width="6px",
                    height="6px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.ACCENT,
                    box_shadow=f"0 0 8px {styles.ACCENT}",
                    flex_shrink="0",
                ),
                rx.text(
                    "TOTAL CERTIFICATIONS & HONORS",
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    font_weight="600",
                    letter_spacing="0.14em",
                    color=styles.ACCENT,
                ),
                align="center",
                spacing="2",
            ),
            rx.hstack(
                rx.text(
                    f"{total:02d}",
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_size=rx.breakpoints(initial="40px", md="46px"),
                    font_weight="500",
                    line_height="1",
                    letter_spacing="-0.03em",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.vstack(
                    rx.text(
                        "Verified Credentials",
                        font_family=styles.FONT_SANS,
                        font_size="13px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                        line_height="1.2",
                    ),
                    rx.text(
                        f"Across {len(CERTIFICATION_TABS)} categories",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_MUTED,
                        line_height="1.2",
                    ),
                    spacing="1",
                    align="start",
                ),
                align="center",
                spacing="3",
                margin_top="4px",
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        padding="16px 20px",
        border_radius="18px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        width=rx.breakpoints(initial="100%", md="auto"),
        min_width=rx.breakpoints(initial="100%", md="290px"),
        max_width=rx.breakpoints(initial="100%", md="340px"),
        flex_shrink="0",
    )


def certifications_section() -> rx.Component:
    """Render the enclosed 07 · CERTIFICATIONS & RECOGNITION section (tabs + 3-col grid + lightbox)."""
    counts = {
        tab["id"]: sum(1 for c in CERTIFICATIONS if c["category"] == tab["id"])
        for tab in CERTIFICATION_TABS
    }
    total_certs = len(CERTIFICATIONS)
    return rx.el.section(
        rx.box(
            rx.vstack(
                rx.flex(
                    rx.box(
                        _section_header(
                            CERTIFICATIONS_HEADER["kicker"],
                            CERTIFICATIONS_HEADER["title"],
                            CERTIFICATIONS_HEADER["subtitle"],
                        ),
                        flex="1",
                        min_width="260px",
                    ),
                    _cert_total_stat_card(total_certs),
                    justify="between",
                    align=rx.breakpoints(initial="start", md="end"),
                    wrap="wrap",
                    gap="24px",
                    width="100%",
                ),
                # Category filter tabs
                rx.flex(
                    *[
                        _cert_filter_tab(tab, counts[tab["id"]], idx == 0)
                        for idx, tab in enumerate(CERTIFICATION_TABS)
                    ],
                    wrap="wrap",
                    gap="8px",
                    width="100%",
                ),
                rx.grid(
                    *[_certification_card(cert) for cert in CERTIFICATIONS],
                    columns=rx.breakpoints(initial="1", md="2", lg="3"),
                    gap="20px",
                    width="100%",
                    align_items="start",
                ),
                spacing="6",
                align="start",
                width="100%",
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="24px", md="36px"),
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
        _cert_lightbox_modal(),
        id="certifications",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="16px", md="24px"),
        custom_attrs={"data-cert-section": "1"},
    )
