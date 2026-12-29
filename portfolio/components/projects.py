"""Scroll-driven Sticky Stacking Project Deck (dfyzen.com inspired)."""

import reflex as rx

from portfolio import styles
from portfolio.data import MOBILE_PROJECT_FILTERS, PROJECTS


def _stack_tag(tag: str) -> rx.Component:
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
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _github_button(url: str) -> rx.Component:
    return rx.link(
        rx.flex(
            rx.text("View on GitHub", font_size="13px", font_weight="600"),
            rx.icon("arrow-up-right", size=15),
            align="center",
            gap="6px",
        ),
        href=url,
        is_external=True,
        class_name="btn-press",
        display="inline-flex",
        align_items="center",
        padding="9px 16px",
        border_radius=styles.RADIUS_PILL,
        background=styles.ACCENT_TINT,
        color=styles.ACCENT,
        border="1px solid",
        border_color=styles.ACCENT_BORDER,
        text_decoration="none",
        _hover={"background": styles.BUTTON_SECONDARY_HOVER},
    )


def _svg_node(
    x: int,
    y: int,
    w: int,
    h: int,
    title: str,
    subtitle: str | None = None,
    highlight: bool = False,
    accent: str = "#14B8A6",
) -> rx.Component:
    """Render a spacious rounded node inside a 440x215 schematic SVG."""
    box_fill = rx.color_mode_cond(light="#FFFFFF", dark="#11151E")
    box_stroke = rx.color_mode_cond(light="#CBD5E1", dark="#2A3447")
    accent_fill = rx.color_mode_cond(light="#F0FDFA", dark="rgba(45, 212, 191, 0.12)")
    label_fill = rx.color_mode_cond(light="#0F172A", dark="#F8FAFC")
    sub_fill = rx.color_mode_cond(light="#64748B", dark="#94A3B8")

    cx = str(x + w // 2)
    title_y = str(y + (26 if subtitle else h // 2 + 4))
    elements: list[rx.Component] = [
        rx.el.rect(
            x=str(x),
            y=str(y),
            width=str(w),
            height=str(h),
            rx="10",
            fill=accent_fill if highlight else box_fill,
            stroke=accent if highlight else box_stroke,
            stroke_width="1.5",
        ),
        rx.el.text(
            title,
            x=cx,
            y=title_y,
            text_anchor="middle",
            font_size="10.5",
            font_weight="700" if highlight else "600",
            fill=accent if highlight else label_fill,
        ),
    ]
    if subtitle:
        elements.append(
            rx.el.text(
                subtitle,
                x=cx,
                y=str(y + 44),
                text_anchor="middle",
                font_size="9",
                fill=sub_fill,
            )
        )
    return rx.fragment(*elements)


def _svg_line(x1: int, y1: int, x2: int, y2: int, accent: str | None = None) -> rx.Component:
    stroke_muted = rx.color_mode_cond(light="#94A3B8", dark="#475569")
    return rx.el.line(
        x1=str(x1),
        y1=str(y1),
        x2=str(x2),
        y2=str(y2),
        stroke=accent if accent else stroke_muted,
        stroke_width="1.5",
    )


def _project_schematic(project: dict) -> rx.Component:
    """Render a unique, crisp vector schematic tailored to each project."""
    pid = project["id"]
    accent = project["accent_hex"]

    if pid == "wasterefine":
        h_left, h_right = "ARCHITECTURE PIPELINE", "2,213 IMAGES · 4 CLASSES"
        nodes = [
            _svg_node(10, 36, 98, 62, "Waste Frame", "RGB Input"),
            _svg_line(108, 67, 130, 67),
            _svg_node(130, 36, 126, 62, "DINOv2 ViT", "Self-Supervised", True, accent),
            _svg_line(256, 67, 276, 67),
            _svg_node(276, 18, 154, 42, "Multi-Scale Decoder"),
            _svg_node(276, 74, 154, 42, "Boundary Head", highlight=True, accent=accent),
            _svg_line(193, 98, 193, 146),
            _svg_line(353, 116, 353, 146, accent),
            _svg_node(
                36,
                146,
                368,
                56,
                "Boundary-Refined Segmentation Mask",
                "Paper · Soft Plastic · Rigid Plastic · Metal",
                True,
                accent,
            ),
        ]
    elif pid == "stockwatch":
        h_left, h_right = "MARKET INTELLIGENCE", "LIVE QUOTES · AI DIGEST"
        nodes = [
            _svg_node(14, 24, 126, 44, "Live Price Feed"),
            _svg_node(14, 82, 126, 44, "Financial News"),
            _svg_line(140, 46, 174, 72),
            _svg_line(140, 104, 174, 78),
            _svg_node(174, 42, 124, 64, "AI Summarizer", "LLM Pipeline", True, accent),
            _svg_line(298, 74, 322, 74, accent),
            _svg_node(322, 42, 104, 64, "Watchlists", "Signal Score"),
            _svg_line(374, 106, 374, 146, accent),
            _svg_node(
                64,
                146,
                336,
                54,
                "Automated Alerts & Email Digest",
                "Real-Time Tracking · Investor Summaries",
                True,
                accent,
            ),
        ]
    elif pid == "student-performance":
        h_left, h_right = "EDUCATIONAL DATA MINING", "8,599 STUDENTS"
        nodes = [
            _svg_node(12, 34, 118, 64, "Student Survey", "8,599 Records"),
            _svg_line(130, 66, 156, 66),
            _svg_node(156, 34, 130, 64, "EDA & Clustering", "Unsupervised", True, accent),
            _svg_line(286, 66, 312, 66, accent),
            _svg_node(312, 34, 116, 64, "Random Forest", "Classifier"),
            _svg_line(221, 98, 221, 146),
            _svg_line(370, 98, 370, 146, accent),
            _svg_node(
                44,
                146,
                352,
                54,
                "Socioeconomic Outcome Insights",
                "Family · School Type · Parent Education",
                True,
                accent,
            ),
        ]
    elif pid == "smart-car-rental":
        h_left, h_right = "MULTI-MCU IOT TOPOLOGY", "ZERO SPI CONFLICT"
        nodes = [
            _svg_node(12, 30, 124, 62, "RFID + IR Gate", "Access & Alarms"),
            _svg_line(136, 61, 162, 61),
            _svg_node(162, 30, 130, 62, "Dual Arduino R3", "Motor Isolation", True, accent),
            _svg_line(292, 61, 316, 61, accent),
            _svg_node(316, 30, 112, 62, "ESP32 + CAM", "MJPEG + GPS"),
            _svg_line(227, 92, 227, 144),
            _svg_line(372, 92, 372, 144, accent),
            _svg_node(
                44,
                144,
                352,
                56,
                "Real-Time Rental Billing & Telemetry",
                "I2C 16x2 LCD · UBLOX NEO-6M Wi-Fi",
                True,
                accent,
            ),
        ]
    elif pid == "highway-surfer":
        h_left, h_right = "3D GRAPHICS PIPELINE", "PURE PYTHON + PYOPENGL"
        nodes = [
            _svg_node(10, 34, 116, 62, "Perspective Cam", "3D Projection"),
            _svg_line(126, 65, 146, 65),
            _svg_node(146, 34, 144, 62, "Kinematics Engine", "Lane + Jump/Slide", True, accent),
            _svg_line(290, 65, 310, 65, accent),
            _svg_node(310, 34, 120, 62, "Bounding Box", "Collision Check"),
            _svg_line(218, 96, 218, 146),
            _svg_line(370, 96, 370, 146, accent),
            _svg_node(
                44,
                146,
                352,
                54,
                "Procedural Obstacles & Dynamic HUD",
                "Real-Time Lighting · Progressive Speed",
                True,
                accent,
            ),
        ]
    else:
        h_left, h_right = "DIGITAL LOGIC AUTONOMY", "<20 NS LATENCY"
        nodes = [
            _svg_node(10, 34, 114, 62, "Dual LM358 IR", "8–10cm Range"),
            _svg_line(124, 65, 144, 65),
            _svg_node(144, 34, 146, 62, "TTL 7404 Logic", "No Microcontroller", True, accent),
            _svg_line(290, 65, 308, 65, accent),
            _svg_node(308, 34, 122, 62, "L298N Driver", "TT Gear Motors"),
            _svg_line(217, 96, 217, 146),
            _svg_line(369, 96, 369, 146, accent),
            _svg_node(
                44,
                146,
                352,
                54,
                "Verilog HDL & 2D Python Verification",
                "Combinational Truth Tables · Trajectory Sim",
                True,
                accent,
            ),
        ]

    return rx.box(
        rx.vstack(
            rx.flex(
                rx.text(
                    h_left,
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    font_weight="500",
                    letter_spacing="0.06em",
                    color=styles.TEXT_MUTED,
                ),
                rx.text(
                    h_right,
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    font_weight="600",
                    color=accent,
                ),
                wrap="wrap",
                align="center",
                justify="between",
                gap="8px",
                width="100%",
            ),
            rx.el.svg(
                *nodes,
                view_box="0 0 440 214",
                style={"width": "100%", "height": "auto", "display": "block"},
                role="img",
                aria_label=f"{project['short_label']} architecture diagram",
            ),
            spacing="3",
            width="100%",
        ),
        padding=rx.breakpoints(initial="16px", md="22px"),
        border_radius=styles.RADIUS_INNER,
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        width="100%",
        height="100%",
        display="flex",
        align_items="center",
    )


def _dfy_live_cta(url: str) -> rx.Component:
    """Render a secondary pill CTA linking to a live hosted deployment."""
    return rx.link(
        rx.hstack(
            rx.text(
                "Live App",
                font_family=styles.FONT_SANS,
                font_size="13px",
                font_weight="600",
            ),
            rx.icon("external-link", size=14),
            align="center",
            spacing="2",
        ),
        href=url,
        is_external=True,
        display="inline-flex",
        align_items="center",
        padding="9px 16px",
        border_radius=styles.RADIUS_PILL,
        background=styles.BUTTON_SECONDARY_BG,
        color=styles.TEXT_PRIMARY,
        border="1px solid",
        border_color=styles.BUTTON_SECONDARY_BORDER,
        text_decoration="none",
        class_name="btn-press",
        _hover={
            "background": styles.BUTTON_SECONDARY_HOVER,
            "border_color": styles.BORDER_STRONG,
        },
    )


def _dfy_primary_cta(url: str, accent: str) -> rx.Component:
    """Render a dfyzen-style solid accent CTA pill with circular arrow disc."""
    return rx.link(
        rx.text(
            "View on GitHub",
            font_family=styles.FONT_SANS,
            font_size="13px",
            font_weight="600",
            color="#0A0F1C",
        ),
        rx.box(
            rx.icon("arrow-up-right", size=14, color="#FFFFFF"),
            width="28px",
            height="28px",
            border_radius=styles.RADIUS_PILL,
            background="#0A0F1C",
            display="inline-flex",
            align_items="center",
            justify_content="center",
            flex_shrink="0",
        ),
        href=url,
        is_external=True,
        display="inline-flex",
        align_items="center",
        gap="10px",
        padding="6px 6px 6px 18px",
        border_radius=styles.RADIUS_PILL,
        background=accent,
        text_decoration="none",
        class_name="dfy-cta-pill",
    )


def _dfy_case_study_cta(project_id: str, accent: str) -> rx.Component:
    """Render an accent-filled pill CTA opening the NDA-safe Case Study modal."""
    return rx.el.button(
        rx.text(
            "Read Case Study",
            font_family=styles.FONT_SANS,
            font_size="13px",
            font_weight="600",
            color="#0B0F1A",
        ),
        rx.box(
            rx.icon("arrow-right", size=14, color=accent),
            width="28px",
            height="28px",
            border_radius=styles.RADIUS_PILL,
            background="#0B0F1A",
            display="inline-flex",
            align_items="center",
            justify_content="center",
            flex_shrink="0",
        ),
        custom_attrs={
            "data-case-trigger": project_id,
            "type": "button",
        },
        display="inline-flex",
        align_items="center",
        gap="10px",
        padding="6px 6px 6px 18px",
        border_radius=styles.RADIUS_PILL,
        background=accent,
        border="none",
        cursor="pointer",
        class_name="dfy-cta-pill",
    )


def _case_study_section_block(label: str, body: str | list[str], accent: str) -> rx.Component:
    """Render one structured Case Study section (paragraph or bullet list)."""
    if isinstance(body, list):
        content = rx.vstack(
            *[
                rx.hstack(
                    rx.box(
                        width="5px",
                        height="5px",
                        border_radius=styles.RADIUS_PILL,
                        background=accent,
                        margin_top="8px",
                        flex_shrink="0",
                    ),
                    rx.text(
                        item,
                        font_family=styles.FONT_SANS,
                        font_size="13.5px",
                        line_height="1.65",
                        color="#CBD5E1",
                    ),
                    align="start",
                    spacing="3",
                    width="100%",
                )
                for item in body
            ],
            spacing="2",
            align="start",
            width="100%",
        )
    else:
        content = rx.text(
            body,
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            line_height="1.7",
            color="#CBD5E1",
        )

    return rx.vstack(
        rx.text(
            label.upper(),
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.14em",
            color=accent,
        ),
        content,
        spacing="2",
        align="start",
        width="100%",
        padding_top="14px",
        border_top="1px solid rgba(255, 255, 255, 0.08)",
    )


def _case_study_modal(project: dict) -> rx.Component:
    """Render a scrollable, client-side NDA-safe Case Study modal for Unilever R&D projects."""
    cs = project["case_study"]
    accent = project["accent_hex"]
    return rx.box(
        rx.box(
            # Sticky Modal Header
            rx.flex(
                rx.vstack(
                    rx.text(
                        f"PROJECT CASE STUDY · {project['dates'].upper()}",
                        font_family=styles.FONT_MONO,
                        font_size="10.5px",
                        font_weight="600",
                        letter_spacing="0.14em",
                        color=accent,
                    ),
                    rx.text(
                        cs["full_title"],
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size=rx.breakpoints(initial="20px", md="26px"),
                        font_weight="500",
                        line_height="1.2",
                        color="#F8FAFC",
                    ),
                    spacing="1",
                    align="start",
                    flex="1",
                    min_width="0",
                ),
                rx.el.button(
                    rx.icon("x", size=18),
                    custom_attrs={
                        "data-case-close": project["id"],
                        "type": "button",
                        "aria-label": "Close case study",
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
                align="start",
                gap="16px",
                width="100%",
                padding_bottom="14px",
                border_bottom="1px solid rgba(255, 255, 255, 0.1)",
            ),
            # Scrollable Case Study Body
            rx.box(
                rx.vstack(
                    # Meta bar: Role / Organization / Outcome + NDA Notice
                    rx.grid(
                        rx.vstack(
                            rx.text("ROLE", font_family=styles.FONT_MONO, font_size="9.5px", letter_spacing="0.12em", color="#94A3B8"),
                            rx.text(project["role"], font_family=styles.FONT_SANS, font_size="13px", font_weight="600", color="#F8FAFC"),
                            spacing="1",
                            align="start",
                        ),
                        rx.vstack(
                            rx.text("ORGANIZATION", font_family=styles.FONT_MONO, font_size="9.5px", letter_spacing="0.12em", color="#94A3B8"),
                            rx.text(project["client"], font_family=styles.FONT_SANS, font_size="13px", font_weight="600", color="#F8FAFC"),
                            spacing="1",
                            align="start",
                        ),
                        rx.vstack(
                            rx.text("TIMELINE", font_family=styles.FONT_MONO, font_size="9.5px", letter_spacing="0.12em", color="#94A3B8"),
                            rx.text(project["dates"], font_family=styles.FONT_SANS, font_size="13px", font_weight="600", color="#F8FAFC"),
                            spacing="1",
                            align="start",
                        ),
                        columns=rx.breakpoints(initial="1", sm="3"),
                        gap="12px",
                        width="100%",
                        padding="14px",
                        border_radius="14px",
                        background="rgba(255, 255, 255, 0.04)",
                        border="1px solid rgba(255, 255, 255, 0.09)",
                    ),
                    # Animated Diagram Showcase
                    rx.box(
                        rx.image(
                            src=project["animated_svg"],
                            alt=f"{project['title']} animated diagram",
                            width="100%",
                            max_height="340px",
                            object_fit="contain",
                            display="block",
                        ),
                        width="100%",
                        padding="10px",
                        border_radius="14px",
                        background="#F4EFE6",
                        overflow="hidden",
                    ),
                    # NDA Confidentiality Notice
                    rx.hstack(
                        rx.icon("shield-check", size=14, color=accent),
                        rx.text(
                            f"NDA-Safe Summary: {project['confidentiality_note']}",
                            font_family=styles.FONT_MONO,
                            font_size="11px",
                            line_height="1.5",
                            color="#94A3B8",
                        ),
                        align="start",
                        spacing="2",
                        padding="10px 12px",
                        border_radius="10px",
                        background="rgba(255, 255, 255, 0.03)",
                        border="1px solid rgba(255, 255, 255, 0.08)",
                        width="100%",
                    ),
                    _case_study_section_block("01 · Problem", cs["problem"], accent),
                    _case_study_section_block("02 · Context", cs["context"], accent),
                    _case_study_section_block("03 · Goal", cs["goal"], accent),
                    _case_study_section_block("04 · Engineering & Analytical Solution", cs["solution"], accent),
                    _case_study_section_block("05 · Process", cs["process"], accent),
                    _case_study_section_block("06 · Key Challenges", cs["challenges"], accent),
                    _case_study_section_block("07 · Measurable Outcomes", cs["outcomes"], accent),
                    _case_study_section_block("08 · Reflection", cs["reflection"], accent),
                    spacing="4",
                    align="start",
                    width="100%",
                ),
                max_height="72vh",
                overflow_y="auto",
                padding_top="16px",
                padding_right="6px",
                width="100%",
            ),
            width="100%",
            max_width="820px",
            padding=rx.breakpoints(initial="18px", md="26px"),
            border_radius="22px",
            background="#0F1524",
            border="1px solid rgba(255, 255, 255, 0.14)",
            box_shadow="0 28px 80px rgba(0, 0, 0, 0.65)",
        ),
        class_name="cert-lightbox",
        custom_attrs={
            "data-case-modal": project["id"],
            "aria-hidden": "true",
        },
    )


_SCENT_MIST_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 46" width="54" height="40" '
    'fill="none" aria-hidden="true">'
    '<path class="apparatus-mist-wisp" d="M22 40 C17 30, 26 22, 20 10" stroke="#7DD3FC" '
    'stroke-width="2.4" stroke-linecap="round" opacity="0.7"/>'
    '<path class="apparatus-mist-wisp delay-1" d="M32 42 C36 30, 28 20, 34 8" stroke="#FDBA74" '
    'stroke-width="2.4" stroke-linecap="round" opacity="0.75"/>'
    '<path class="apparatus-mist-wisp delay-2" d="M42 40 C46 31, 38 23, 44 12" stroke="#E0F2FE" '
    'stroke-width="2.2" stroke-linecap="round" opacity="0.65"/>'
    '</svg>'
)


def _apparatus_comparison_stage(cfg: dict) -> rx.Component:
    """Render Option 1: Side-by-Side Real Photos (Imported vs. Old Dhaka Build) + Callout Pins & Scent Mist."""
    hotspots = [
        # (dot_x, dot_y, label_left, label_top, label_text)
        ("24%", "17%", "34%", "11%", "Glass Funnel"),
        ("32%", "57%", "40%", "47%", "2-Neck Flask"),
        ("83%", "77%", "46%", "62%", "Bulb & Tubing"),
    ]
    return rx.flex(
        rx.grid(
            # Left Panel: Imported Reference (Real Photo, click to enlarge)
            rx.vstack(
                rx.box(
                    rx.text(
                        cfg["imported_badge"],
                        font_family=styles.FONT_MONO,
                        font_size="9px",
                        font_weight="600",
                        letter_spacing="0.06em",
                        color=styles.TEXT_SECONDARY,
                    ),
                    padding="3px 9px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BG_SURFACE,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                ),
                rx.box(
                    rx.image(
                        src=cfg["imported_src"],
                        alt=cfg["imported_title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        cursor="pointer",
                        class_name="photo-showcase-img",
                        custom_attrs={
                            "data-cert-trigger": "1",
                            "data-cert-src": cfg["imported_src"],
                            "data-cert-title": cfg["imported_title"],
                            "data-cert-issuer": cfg["imported_caption"],
                        },
                    ),
                    position="relative",
                    width="100%",
                    aspect_ratio="800 / 860",
                    border_radius="12px",
                    overflow="hidden",
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    background="#090E1A",
                ),
                spacing="2",
                align="start",
                width="100%",
            ),
            # Right Panel: Old Dhaka Local Build (Highlighted + Callouts + Rising Mist + Click to Enlarge)
            rx.vstack(
                rx.box(
                    rx.text(
                        cfg["local_badge"],
                        font_family=styles.FONT_MONO,
                        font_size="9px",
                        font_weight="600",
                        letter_spacing="0.06em",
                        color=rx.color_mode_cond(light="#047857", dark="#34D399"),
                    ),
                    padding="3px 9px",
                    border_radius=styles.RADIUS_PILL,
                    background=rx.color_mode_cond(
                        light="rgba(16, 185, 129, 0.12)",
                        dark="rgba(16, 185, 129, 0.16)",
                    ),
                    border="1px solid",
                    border_color=rx.color_mode_cond(
                        light="rgba(16, 185, 129, 0.35)",
                        dark="rgba(52, 211, 153, 0.38)",
                    ),
                ),
                rx.box(
                    rx.image(
                        src=cfg["local_src"],
                        alt=cfg["local_title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        cursor="pointer",
                        class_name="photo-showcase-img",
                        custom_attrs={
                            "data-cert-trigger": "1",
                            "data-cert-src": cfg["local_src"],
                            "data-cert-title": cfg["local_title"],
                            "data-cert-issuer": cfg["local_caption"],
                        },
                    ),
                    # Subtle rising scent mist above the Glass Funnel mouth
                    rx.box(
                        rx.html(_SCENT_MIST_SVG),
                        position="absolute",
                        left="9%",
                        top="0%",
                        pointer_events="none",
                        z_index="2",
                    ),
                    # Interactive pulsing hotspot pins + crisp labels
                    *[
                        rx.fragment(
                            rx.box(
                                class_name="apparatus-pin-dot",
                                style={"left": dx, "top": dy},
                            ),
                            rx.box(
                                lbl,
                                class_name="apparatus-pin-label",
                                style={"left": lx, "top": ly},
                            ),
                        )
                        for dx, dy, lx, ly, lbl in hotspots
                    ],
                    position="relative",
                    width="100%",
                    aspect_ratio="800 / 860",
                    border_radius="12px",
                    overflow="hidden",
                    border="2px solid",
                    border_color="#F97316",
                    box_shadow="0 0 0 3px rgba(249, 115, 22, 0.14)",
                    background="#090E1A",
                ),
                spacing="2",
                align="start",
                width="100%",
            ),
            columns=rx.breakpoints(initial="1", sm="2"),
            gap="12px",
            width="100%",
        ),
        # Clean bottom summary bar
        rx.flex(
            rx.text(
                "Nawabpur · Hatkhola · Mitford · Click photo to enlarge",
                font_family=styles.FONT_MONO,
                font_size="9.5px",
                color=styles.TEXT_MUTED,
            ),
            rx.box(
                rx.text(
                    "~65% Cost Reduction · 100% Local",
                    font_family=styles.FONT_MONO,
                    font_size="9.5px",
                    font_weight="600",
                    color=rx.color_mode_cond(light="#047857", dark="#34D399"),
                ),
                padding="3px 10px",
                border_radius=styles.RADIUS_PILL,
                background=rx.color_mode_cond(
                    light="rgba(16, 185, 129, 0.12)",
                    dark="rgba(16, 185, 129, 0.16)",
                ),
                border="1px solid",
                border_color=rx.color_mode_cond(
                    light="rgba(16, 185, 129, 0.35)",
                    dark="rgba(52, 211, 153, 0.38)",
                ),
            ),
            justify="between",
            align="center",
            wrap="wrap",
            gap="8px",
            width="100%",
            padding_top="10px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        direction="column",
        justify="between",
        gap="10px",
        width="100%",
        height="100%",
        padding="12px",
    )


def _shelf_scanner_stage(cfg: dict) -> rx.Component:
    """Render Option 1: Interactive Shelf-Audit Scanner + Live Sync Strip over enhanced Dhaka shelf photos."""
    slides = cfg["slides"]

    def _slide_view(slide: dict, idx: int) -> rx.Component:
        return rx.box(
            rx.image(
                src=slide["src"],
                alt=slide["title"],
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                cursor="pointer",
                class_name="photo-showcase-img",
                custom_attrs={
                    "data-cert-trigger": "1",
                    "data-cert-src": slide["src"],
                    "data-cert-title": slide["title"],
                    "data-cert-issuer": slide["caption"],
                },
            ),
            # Sweeping cyan live audit scan beam
            rx.box(class_name="shelf-scan-beam"),
            # Pixel-verified translucent audit bounding boxes + crisp callout pills
            *[
                rx.box(
                    rx.box(
                        b["label"],
                        class_name=(
                            "shelf-audit-pill pos-top"
                            if b.get("pos") == "top"
                            else "shelf-audit-pill pos-bottom"
                        ),
                    ),
                    class_name="shelf-audit-box",
                    style={
                        "left": b["left"],
                        "top": b["top"],
                        "width": b["width"],
                        "height": b["height"],
                    },
                )
                for b in slide["boxes"]
            ],
            position="relative",
            width="100%",
            aspect_ratio="16 / 9",
            border_radius="12px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
            class_name="shelf-slide-pane is-active" if idx == 0 else "shelf-slide-pane",
            custom_attrs={"data-shelf-slide": str(idx)},
        )

    return rx.flex(
        # Top category tab switcher + channel badge
        rx.flex(
            rx.hstack(
                *[
                    rx.el.button(
                        s["tab"],
                        class_name="shelf-tab-btn is-active" if idx == 0 else "shelf-tab-btn",
                        custom_attrs={
                            "data-shelf-tab": str(idx),
                            "type": "button",
                        },
                    )
                    for idx, s in enumerate(slides)
                ],
                spacing="1",
                align="center",
                padding="3px",
                border_radius=styles.RADIUS_PILL,
                background=styles.BG_SURFACE,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            rx.box(
                rx.text(
                    cfg["channel_badge"],
                    font_family=styles.FONT_MONO,
                    font_size="9px",
                    font_weight="600",
                    letter_spacing="0.08em",
                    color=styles.TEXT_MUTED,
                ),
                padding="4px 9px",
                border_radius="8px",
                background=styles.BG_SURFACE,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            justify="between",
            align="center",
            wrap="wrap",
            gap="8px",
            width="100%",
        ),
        # Main 16:9 Live Scanned Shelf Frame (click any shelf to view full-res in lightbox)
        rx.box(
            *[_slide_view(s, idx) for idx, s in enumerate(slides)],
            width="100%",
        ),
        # Bottom MS Forms -> SharePoint -> Excel Live Sync Strip
        rx.flex(
            rx.text(
                "MS Forms → SharePoint → Excel",
                font_family=styles.FONT_SANS,
                font_size="11.5px",
                font_weight="600",
                color=styles.TEXT_PRIMARY,
            ),
            rx.hstack(
                rx.box(
                    width="6px",
                    height="6px",
                    border_radius=styles.RADIUS_PILL,
                    background="#10B981",
                    box_shadow="0 0 8px #10B981",
                    flex_shrink="0",
                ),
                rx.text(
                    "SYNCED · 4 MARKETS (PTAB)",
                    font_family=styles.FONT_MONO,
                    font_size="9.5px",
                    font_weight="600",
                    letter_spacing="0.06em",
                    color=styles.TEXT_SECONDARY,
                ),
                align="center",
                spacing="2",
            ),
            justify="between",
            align="center",
            wrap="wrap",
            gap="8px",
            width="100%",
            padding_top="8px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        direction="column",
        justify="between",
        gap="10px",
        width="100%",
        height="100%",
        padding="12px",
        custom_attrs={"data-shelf-scanner": "1"},
    )


def _live_walkthrough_stage(cfg: dict) -> rx.Component:
    """Render a tabbed, auto-sliding real browser-frame walkthrough with click-to-enlarge lightbox."""
    slides = cfg["slides"]

    def _slide_frame(slide: dict, idx: int) -> rx.Component:
        return rx.box(
            # Browser top bar
            rx.flex(
                rx.hstack(
                    rx.box(width="8px", height="8px", border_radius="9999px", background="#F87171"),
                    rx.box(width="8px", height="8px", border_radius="9999px", background="#FBBF24"),
                    rx.box(width="8px", height="8px", border_radius="9999px", background="#34D399"),
                    spacing="1",
                    align="center",
                    flex_shrink="0",
                ),
                rx.box(
                    rx.text(
                        slide["url"],
                        font_family=styles.FONT_MONO,
                        font_size="9.5px",
                        color=styles.TEXT_SECONDARY,
                        overflow="hidden",
                        text_overflow="ellipsis",
                        white_space="nowrap",
                    ),
                    flex="1",
                    min_width="0",
                    padding="3px 10px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BG_SURFACE_INNER,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                ),
                rx.hstack(
                    rx.icon("maximize-2", size=11, color=styles.TEXT_MUTED),
                    align="center",
                    flex_shrink="0",
                ),
                align="center",
                gap="8px",
                width="100%",
                padding="7px 10px",
                background=styles.BG_SURFACE,
                border_bottom="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            # Real 16:9 Screenshot
            rx.box(
                rx.image(
                    src=slide["src"],
                    alt=slide["title"],
                    width="100%",
                    height="100%",
                    object_fit="cover",
                    display="block",
                    class_name="walkthrough-shot-img",
                ),
                width="100%",
                aspect_ratio="16 / 9",
                overflow="hidden",
                background="#FFFFFF",
            ),
            border_radius="12px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            box_shadow="0 10px 26px -10px rgba(0, 0, 0, 0.28)",
            cursor="zoom-in",
            class_name="shelf-slide-pane is-active" if idx == 0 else "shelf-slide-pane",
            custom_attrs={
                "data-shelf-slide": str(idx),
                "data-cert-trigger": "1",
                "data-cert-src": slide["src"],
                "data-cert-title": slide["title"],
                "data-cert-issuer": slide["caption"],
                "role": "button",
                "tabIndex": "0",
            },
        )

    return rx.flex(
        # Top Navigation Pill Tabs
        rx.flex(
            rx.hstack(
                *[
                    rx.el.button(
                        s["tab"],
                        type="button",
                        class_name="walkthrough-tab-btn is-active" if idx == 0 else "walkthrough-tab-btn",
                        custom_attrs={"data-shelf-tab": str(idx)},
                    )
                    for idx, s in enumerate(slides)
                ],
                spacing="1",
                align="center",
                flex_wrap="wrap",
            ),
            justify="start",
            align="center",
            width="100%",
        ),
        # Real Live Browser Frame Slides
        rx.box(
            *[_slide_frame(s, idx) for idx, s in enumerate(slides)],
            width="100%",
        ),
        # Bottom Status Strip
        rx.flex(
            rx.hstack(
                rx.box(
                    width="6px",
                    height="6px",
                    border_radius=styles.RADIUS_PILL,
                    background="#10B981",
                    box_shadow="0 0 8px #10B981",
                    flex_shrink="0",
                ),
                rx.text(
                    cfg["footer_left"],
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    font_weight="600",
                    letter_spacing="0.06em",
                    color=styles.TEXT_SECONDARY,
                ),
                align="center",
                spacing="2",
            ),
            rx.text(
                cfg["footer_right"],
                font_family=styles.FONT_MONO,
                font_size="10px",
                color=styles.TEXT_MUTED,
            ),
            justify="between",
            align="center",
            wrap="wrap",
            gap="8px",
            width="100%",
            padding_top="8px",
            border_top="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        direction="column",
        justify="between",
        gap="10px",
        width="100%",
        height="100%",
        padding="12px",
        custom_attrs={"data-shelf-scanner": "1"},
    )


def _dfy_stack_pill(tag: str) -> rx.Component:
    """Render a compact uppercase dfyzen-style tech stack pill."""
    return rx.box(
        rx.text(
            tag.upper(),
            font_family=styles.FONT_MONO,
            font_size="10px",
            font_weight="500",
            letter_spacing="0.12em",
            color=styles.TEXT_MUTED,
        ),
        padding="4px 10px",
        border_radius=styles.RADIUS_PILL,
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        display="inline-flex",
        align_items="center",
    )


def _sticky_project_card(project: dict, idx: int, total: int) -> rx.Component:
    accent = project["accent_hex"]
    idx_label = f"{project['index']} / {str(total).zfill(2)}"

    return rx.el.li(
        rx.el.article(
            # Subtle giant outlined watermark index in bottom-left background
            rx.text(
                project["index"],
                font_family=styles.FONT_SANS,
                font_size=rx.breakpoints(initial="110px", lg="168px"),
                font_weight="700",
                line_height="0.85",
                letter_spacing="-0.06em",
                position="absolute",
                left="24px",
                bottom="16px",
                pointer_events="none",
                user_select="none",
                class_name="dfy-watermark",
                style={"WebkitTextStroke": f"1px {accent}"},
            ),
            rx.box(
                # Left Column (~45%): Metadata, Big Title, Italic Tagline, Summary, 3 Bullets, Stack + Accent CTA
                rx.flex(
                    rx.vstack(
                        # Top Meta Row: 01 / 06 — CATEGORY | DATES
                        rx.flex(
                            rx.hstack(
                                rx.text(
                                    idx_label,
                                    font_family=styles.FONT_MONO,
                                    font_size="11px",
                                    font_weight="600",
                                    letter_spacing="0.08em",
                                    color=accent,
                                ),
                                rx.box(
                                    width="22px",
                                    height="1px",
                                    background=styles.BORDER_STRONG,
                                ),
                                rx.text(
                                    project["category_label"].upper(),
                                    font_family=styles.FONT_MONO,
                                    font_size="10px",
                                    font_weight="600",
                                    letter_spacing="0.2em",
                                    color=styles.TEXT_MUTED,
                                ),
                                align="center",
                                spacing="2",
                            ),
                            rx.text(
                                project["dates"],
                                font_family=styles.FONT_MONO,
                                font_size="10.5px",
                                color=styles.TEXT_MUTED,
                            ),
                            wrap="wrap",
                            align="center",
                            justify="between",
                            gap="8px",
                            width="100%",
                        ),
                        # Big Bold Display Title
                        rx.heading(
                            project["title"],
                            as_="h3",
                            class_name="heading-balance",
                            font_family=styles.FONT_SANS,
                            font_size=rx.breakpoints(initial="28px", md="36px", lg="42px"),
                            font_weight="700",
                            line_height="0.98",
                            letter_spacing="-0.035em",
                            color=styles.TEXT_PRIMARY,
                            margin_top="6px",
                        ),
                        # Italic Newsreader Editorial Tagline tinted in project accent
                        rx.text(
                            project.get("tagline", ""),
                            font_family=styles.FONT_DISPLAY_SERIF,
                            font_style="italic",
                            font_size=rx.breakpoints(initial="18px", md="21px"),
                            font_weight="400",
                            line_height="1.28",
                            letter_spacing="-0.015em",
                            color=accent,
                            margin_top="2px",
                        ),
                        # Short Narrative Paragraph
                        rx.text(
                            project["summary"],
                            class_name="body-pretty",
                            font_family=styles.FONT_SANS,
                            font_size="14px",
                            line_height="1.65",
                            color=styles.TEXT_SECONDARY,
                            margin_top="6px",
                            max_width="460px",
                        ),
                        # 3 Key Deliverable Bullets with glowing accent dots
                        rx.vstack(
                            *[
                                rx.hstack(
                                    rx.box(
                                        width="5px",
                                        height="5px",
                                        border_radius=styles.RADIUS_PILL,
                                        background=accent,
                                        box_shadow=f"0 0 8px {accent}",
                                        margin_top="7px",
                                        flex_shrink="0",
                                    ),
                                    rx.text(
                                        point,
                                        font_family=styles.FONT_SANS,
                                        font_size="13px",
                                        line_height="1.5",
                                        color=styles.TEXT_PRIMARY,
                                        opacity="0.88",
                                    ),
                                    align="start",
                                    spacing="3",
                                    width="100%",
                                )
                                for point in project.get("highlights", [])
                            ],
                            spacing="2",
                            align="start",
                            width="100%",
                            margin_top="8px",
                        ),
                        spacing="2",
                        align="start",
                        width="100%",
                    ),
                    # Bottom-pinned Tech Stack Pills + Accent CTA Pill
                    rx.vstack(
                        rx.flex(
                            *[_dfy_stack_pill(tag) for tag in project["tags"]],
                            wrap="wrap",
                            gap="6px",
                            width="100%",
                        ),
                        rx.flex(
                            (
                                _dfy_case_study_cta(project["id"], accent)
                                if project.get("case_study")
                                else _dfy_primary_cta(project["github_url"], accent)
                            ),
                            (
                                _dfy_live_cta(project["live_url"])
                                if project.get("live_url")
                                else rx.fragment()
                            ),
                            wrap="wrap",
                            align="center",
                            gap="10px",
                            padding_top="4px",
                        ),
                        spacing="3",
                        align="start",
                        width="100%",
                        margin_top="auto",
                        padding_top="20px",
                    ),
                    direction="column",
                    justify="between",
                    height="100%",
                    width="100%",
                    position="relative",
                    z_index="1",
                ),
                # Right Column (~55%): Live-Stage Interactive Demo + LinkedIn Thumbnail Toggle
                rx.box(
                    # Stage top chrome bar: status badge on left, Live Demo / Preview toggle on right
                    rx.flex(
                        rx.hstack(
                            rx.box(
                                width="6px",
                                height="6px",
                                border_radius=styles.RADIUS_PILL,
                                background=accent,
                                box_shadow=f"0 0 8px {accent}",
                                flex_shrink="0",
                            ),
                            rx.text(
                                project.get("stage_badge", project["category_label"]),
                                font_family=styles.FONT_MONO,
                                font_size="10.5px",
                                font_weight="500",
                                letter_spacing="0.06em",
                                color=styles.TEXT_MUTED,
                            ),
                            align="center",
                            spacing="2",
                        ),
                        rx.hstack(
                            rx.el.button(
                                "Live Demo",
                                class_name="stage-mode-btn is-active",
                                custom_attrs={
                                    "data-stage-mode": "demo",
                                    "type": "button",
                                },
                            ),
                            rx.el.button(
                                "Preview",
                                class_name="stage-mode-btn",
                                custom_attrs={
                                    "data-stage-mode": "preview",
                                    "type": "button",
                                },
                            ),
                            spacing="1",
                            align="center",
                        ),
                        justify="between",
                        align="center",
                        gap="8px",
                        wrap="wrap",
                        width="100%",
                        padding="10px 14px",
                        border_bottom="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                    ),
                    # Pane 1: Live Animated Stage (Walkthrough, Shelf Scanner, Apparatus Comparison, Video, Animated SVG, or Canvas)
                    (
                        rx.box(
                            _live_walkthrough_stage(project["live_walkthrough"]),
                            custom_attrs={"data-stage-pane": "demo"},
                            width="100%",
                            flex="1",
                            min_height="340px",
                        )
                        if project.get("live_walkthrough")
                        else (
                        rx.box(
                            _shelf_scanner_stage(project["shelf_scanner"]),
                            custom_attrs={"data-stage-pane": "demo"},
                            width="100%",
                            flex="1",
                            min_height="340px",
                        )
                        if project.get("shelf_scanner")
                        else (
                            rx.box(
                                _apparatus_comparison_stage(project["apparatus_compare"]),
                                custom_attrs={"data-stage-pane": "demo"},
                                width="100%",
                                flex="1",
                                min_height="340px",
                            )
                            if project.get("apparatus_compare")
                            else (
                            rx.box(
                                rx.flex(
                                    rx.box(
                                        rx.el.video(
                                            src=project["demo_video"],
                                            poster=project.get("demo_poster", ""),
                                            auto_play=True,
                                            loop=True,
                                            muted=True,
                                            plays_inline=True,
                                            preload="metadata",
                                            custom_attrs={"data-demo-video": "1"},
                                            style={
                                                "width": "100%",
                                                "height": "100%",
                                                "objectFit": "cover",
                                                "display": "block",
                                            },
                                        ),
                                        width="100%",
                                        aspect_ratio="16 / 9",
                                        border_radius="12px",
                                        overflow="hidden",
                                        background="#090E1A",
                                        border="1px solid",
                                        border_color=styles.BORDER_SUBTLE,
                                        box_shadow="0 12px 32px -10px rgba(0, 0, 0, 0.35)",
                                    ),
                                    rx.flex(
                                        rx.hstack(
                                            rx.box(
                                                width="6px",
                                                height="6px",
                                                border_radius=styles.RADIUS_PILL,
                                                background=accent,
                                                box_shadow=f"0 0 8px {accent}",
                                                flex_shrink="0",
                                            ),
                                            rx.text(
                                                "AI MOTION + LABEL RETOUCHING EXCERPT",
                                                font_family=styles.FONT_MONO,
                                                font_size="10px",
                                                font_weight="600",
                                                letter_spacing="0.08em",
                                                color=styles.TEXT_SECONDARY,
                                            ),
                                            align="center",
                                            spacing="2",
                                        ),
                                        rx.text(
                                            "0:09 LOOP · MUTED",
                                            font_family=styles.FONT_MONO,
                                            font_size="10px",
                                            color=styles.TEXT_MUTED,
                                        ),
                                        justify="between",
                                        align="center",
                                        wrap="wrap",
                                        gap="8px",
                                        width="100%",
                                        padding="10px 4px 0px 4px",
                                    ),
                                    direction="column",
                                    justify="center",
                                    align="center",
                                    width="100%",
                                    height="100%",
                                    min_height="340px",
                                    padding="14px",
                                ),
                                custom_attrs={"data-stage-pane": "demo"},
                                width="100%",
                                flex="1",
                                min_height="340px",
                            )
                            if project.get("demo_video")
                            else (
                                rx.box(
                                    rx.box(
                                        rx.image(
                                            src=project["animated_svg"],
                                            alt=f"{project['title']} live animated diagram",
                                            width="100%",
                                            height="100%",
                                            max_height="370px",
                                            object_fit="contain",
                                            display="block",
                                        ),
                                        display="flex",
                                        align_items="center",
                                        justify_content="center",
                                        width="100%",
                                        height="100%",
                                        min_height="340px",
                                        padding="10px",
                                        background="#F4EFE6",
                                    ),
                                    custom_attrs={"data-stage-pane": "demo"},
                                    width="100%",
                                    flex="1",
                                    min_height="340px",
                                )
                                if (project.get("animated_svg") and not project.get("use_canvas_demo"))
                                else rx.box(
                                    rx.el.canvas(
                                        custom_attrs={"data-demo-canvas": project["id"]},
                                        style={
                                            "width": "100%",
                                            "height": "100%",
                                            "minHeight": "340px",
                                            "display": "block",
                                            "cursor": "crosshair",
                                        },
                                    ),
                                    custom_attrs={"data-stage-pane": "demo"},
                                    width="100%",
                                    flex="1",
                                    min_height="340px",
                                )
                            )
                        )
                    )
                    )
                    ),
                    # Pane 2: Real LinkedIn Project Thumbnail (hidden until Preview clicked)
                    rx.box(
                        rx.image(
                            src=project.get("thumbnail", ""),
                            alt=f"{project['title']} preview",
                            width="100%",
                            height="100%",
                            max_height="380px",
                            object_fit="contain",
                            display="block",
                            border_radius="12px",
                        ),
                        custom_attrs={"data-stage-pane": "preview"},
                        display="none",
                        align_items="center",
                        justify_content="center",
                        padding="14px",
                        width="100%",
                        flex="1",
                        min_height="340px",
                    ),
                    custom_attrs={"data-stage-wrap": "1"},
                    display="flex",
                    flex_direction="column",
                    width="100%",
                    height="100%",
                    border_radius="20px",
                    overflow="hidden",
                    background=styles.BG_SURFACE_INNER,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    position="relative",
                    z_index="1",
                    style={
                        "backgroundImage": f"radial-gradient(ellipse 70% 55% at 50% 0%, {accent}12, transparent 70%)",
                    },
                ),
                display="grid",
                grid_template_columns=rx.breakpoints(
                    initial="1fr",
                    lg="minmax(0, 0.92fr) minmax(0, 1.08fr)",
                ),
                gap=rx.breakpoints(initial="22px", lg="36px"),
                align_items="stretch",
                width="100%",
                min_height=rx.breakpoints(initial="auto", lg="480px"),
            ),
            position="relative",
            width="100%",
            overflow="hidden",
        ),
        id=f"project-{project['index']}",
        scroll_margin_top="92px",
        class_name="project-sticky-card is-collapsed" if idx >= 8 else "project-sticky-card",
        data_sticky_card="1",
        custom_attrs={
            "data-card-accent": accent,
            "data-proj-extra": "1" if idx >= 8 else "0",
        },
        style={
            "--card-idx": str(idx),
            "backgroundImage": f"radial-gradient(ellipse 58% 48% at 8% 0%, {accent}18, transparent 68%)",
            "boxShadow": f"inset 0 1px 0 0 {accent}50",
        },
        padding=rx.breakpoints(initial="22px", md="36px"),
        border_radius="28px",
        background_color=rx.color_mode_cond(
            light="rgba(248, 247, 243, 0.90)",
            dark="rgba(19, 29, 38, 0.94)",
        ),
        backdrop_filter="blur(18px)",
        border="1px solid",
        border_color=styles.BORDER_SURFACE,
        width="100%",
    )


def _mobile_filter_key(project: dict) -> str:
    cat = project.get("category", "")
    if cat in ("software", "web"):
        return "fullstack"
    return cat or "ai"


def _mobile_preview_info(project: dict) -> tuple[str, bool, str]:
    """Return (fallback_image_src, is_light_diagram, badge_text) for the mobile swipe card & sheet."""
    if project.get("demo_video"):
        return project.get("demo_poster", ""), False, "LIVE VIDEO DEMO"
    if project.get("apparatus_compare"):
        return project["apparatus_compare"]["local_src"], False, "LIVE HARDWARE"
    if project.get("live_walkthrough"):
        return project["live_walkthrough"]["slides"][0]["src"], False, "LIVE WEB APP"
    if project.get("shelf_scanner"):
        return project["shelf_scanner"]["slides"][0]["src"], False, "LIVE FIELD AUDIT"
    if project.get("animated_svg") and not project.get("use_canvas_demo"):
        return project["animated_svg"], True, "LIVE DIAGRAM"
    return project.get("thumbnail", ""), False, "LIVE DEMO"


def _mobile_live_stage(project: dict, idx: int) -> rx.Component:
    """Render the live animated project preview (canvas, video, scanner, mist, or SVG) for mobile."""
    if project.get("demo_video"):
        return rx.el.video(
            src=project["demo_video"],
            poster=project.get("demo_poster", ""),
            auto_play=True,
            loop=True,
            muted=True,
            plays_inline=True,
            preload="metadata",
            custom_attrs={"data-demo-video": "1"},
            style={
                "width": "100%",
                "height": "100%",
                "objectFit": "cover",
                "display": "block",
                "pointerEvents": "none",
            },
        )

    if project.get("apparatus_compare"):
        cfg = project["apparatus_compare"]
        return rx.box(
            rx.image(
                src=cfg["local_src"],
                alt=cfg["local_title"],
                width="100%",
                height="100%",
                object_fit="cover",
                display="block",
                loading="lazy",
            ),
            rx.box(
                rx.html(_SCENT_MIST_SVG),
                position="absolute",
                left="10%",
                top="0%",
                pointer_events="none",
                z_index="2",
            ),
            rx.box(class_name="apparatus-pin-dot", style={"left": "28%", "top": "30%"}),
            rx.box(class_name="apparatus-pin-dot", style={"left": "68%", "top": "52%"}),
            rx.box(class_name="apparatus-pin-dot", style={"left": "44%", "top": "74%"}),
            position="relative",
            width="100%",
            height="100%",
            pointer_events="none",
        )

    if project.get("live_walkthrough"):
        slides = project["live_walkthrough"]["slides"]
        return rx.box(
            *[
                rx.box(
                    rx.image(
                        src=s["src"],
                        alt=s["title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        loading="lazy",
                    ),
                    class_name="mob-live-slide is-active" if s_idx == 0 else "mob-live-slide",
                    custom_attrs={"data-shelf-slide": str(s_idx)},
                )
                for s_idx, s in enumerate(slides)
            ],
            rx.box(
                *[
                    rx.el.span(
                        class_name="mob-live-dot is-active" if s_idx == 0 else "mob-live-dot",
                        custom_attrs={"data-shelf-tab": str(s_idx)},
                    )
                    for s_idx in range(len(slides))
                ],
                class_name="mob-live-dots",
            ),
            position="relative",
            width="100%",
            height="100%",
            pointer_events="none",
            custom_attrs={"data-shelf-scanner": "1"},
        )

    if project.get("shelf_scanner"):
        slides = project["shelf_scanner"]["slides"]
        return rx.box(
            *[
                rx.box(
                    rx.image(
                        src=s["src"],
                        alt=s["title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        loading="lazy",
                    ),
                    rx.box(class_name="shelf-scan-beam"),
                    class_name="mob-live-slide is-active" if s_idx == 0 else "mob-live-slide",
                    custom_attrs={"data-shelf-slide": str(s_idx)},
                )
                for s_idx, s in enumerate(slides)
            ],
            rx.box(
                *[
                    rx.el.span(
                        class_name="mob-live-dot is-active" if s_idx == 0 else "mob-live-dot",
                        custom_attrs={"data-shelf-tab": str(s_idx)},
                    )
                    for s_idx in range(len(slides))
                ],
                class_name="mob-live-dots",
            ),
            position="relative",
            width="100%",
            height="100%",
            pointer_events="none",
            custom_attrs={"data-shelf-scanner": "1"},
        )

    if project.get("animated_svg") and not project.get("use_canvas_demo"):
        return rx.image(
            src=project["animated_svg"],
            alt=f"{project['title']} live animated diagram",
            width="100%",
            height="100%",
            object_fit="contain",
            display="block",
            loading="lazy",
        )

    return rx.el.canvas(
        custom_attrs={
            "data-demo-canvas": project["id"],
            "data-demo-mobile": "1",
        },
        style={
            "width": "100%",
            "height": "100%",
            "display": "block",
            "pointerEvents": "none",
        },
    )


def _mobile_project_card(project: dict, idx: int, total: int) -> rx.Component:
    """Render one crisp 84%-width swipeable project card with live demo for mobile (<768px)."""
    filter_key = _mobile_filter_key(project)
    preview_src, is_diagram, badge_label = _mobile_preview_info(project)
    has_case_study = bool(project.get("case_study"))
    github_url = project.get("github_url", "")
    live_url = project.get("live_url", "")
    top_tags = project["tags"][:3]

    # Store full details on hidden JSON-free data elements so the Bottom Sheet opens cleanly
    primary_cta = (
        rx.el.button(
            "Read Case Study",
            type="button",
            class_name="mob-proj-primary-btn btn-press",
            custom_attrs={"data-case-trigger": project["id"]},
        )
        if has_case_study
        else rx.el.button(
            "Details & Demo",
            type="button",
            class_name="mob-proj-primary-btn btn-press",
            custom_attrs={"data-mob-proj-open": project["id"]},
        )
    )

    secondary_cta = (
        rx.link(
            rx.flex(
                rx.text("Live App", font_size="12.5px", font_weight="600"),
                rx.icon("arrow-up-right", size=13),
                align="center",
                gap="4px",
            ),
            href=live_url,
            is_external=True,
            underline="none",
            class_name="mob-proj-sec-btn btn-press",
        )
        if live_url
        else (
            rx.link(
                "GitHub",
                href=github_url,
                is_external=True,
                underline="none",
                class_name="mob-proj-sec-btn btn-press",
            )
            if github_url
            else rx.fragment()
        )
    )

    return rx.vstack(
        # Live animated stage (canvas / video / scanner / mist / SVG) — non-blocking so swiping stays smooth
        rx.box(
            _mobile_live_stage(project, idx),
            rx.flex(
                rx.box(
                    width="6px",
                    height="6px",
                    border_radius=styles.RADIUS_PILL,
                    background="#34D399",
                    box_shadow="0 0 8px rgba(52, 211, 153, 0.75)",
                    flex_shrink="0",
                ),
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
            aspect_ratio="520 / 340",
            border_radius="14px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#F4EFE6" if is_diagram else "#080C16",
            padding="6px" if is_diagram else "0",
            cursor="pointer",
            class_name="mob-proj-media-tap",
            custom_attrs={
                ("data-case-trigger" if has_case_study else "data-mob-proj-open"): project["id"],
                "role": "button",
                "tabIndex": "0",
                "aria-label": f"Open {project['title']} details",
            },
        ),
        # Index + Category Kicker
        rx.text(
            f"{project['index']} / {str(total).zfill(2)} · {project['category_label'].upper()}",
            font_family=styles.FONT_MONO,
            font_size="10px",
            font_weight="600",
            letter_spacing="0.1em",
            color=styles.ACCENT,
            white_space="nowrap",
            overflow="hidden",
            text_overflow="ellipsis",
            width="100%",
        ),
        # Title & 1-line hook
        rx.vstack(
            rx.heading(
                project["title"],
                as_="h3",
                font_family=styles.FONT_SANS,
                font_size="19px",
                font_weight="700",
                line_height="1.18",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                project["tagline"],
                class_name="mob-proj-hook",
                font_family=styles.FONT_SANS,
                font_size="13px",
                line_height="1.48",
                color=styles.TEXT_SECONDARY,
            ),
            spacing="1",
            align="start",
            width="100%",
        ),
        # Top 3 tech pills
        rx.flex(
            *[
                rx.box(
                    rx.text(
                        tag,
                        font_family=styles.FONT_MONO,
                        font_size="9.5px",
                        font_weight="500",
                        color=styles.TEXT_SECONDARY,
                        white_space="nowrap",
                    ),
                    padding="3px 8px",
                    border_radius=styles.RADIUS_TAG,
                    background=styles.BG_SURFACE,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                )
                for tag in top_tags
            ],
            wrap="wrap",
            gap="5px",
            width="100%",
        ),
        # Action buttons
        rx.flex(
            primary_cta,
            secondary_cta,
            align="center",
            gap="8px",
            width="100%",
            margin_top="auto",
            padding_top="4px",
        ),
        # Hidden structured data for mobile Bottom Sheet
        rx.box(
            rx.text(project["summary"], custom_attrs={"data-ms-summary": "1"}),
            rx.text(project["dates"], custom_attrs={"data-ms-dates": "1"}),
            rx.text(project["category_label"], custom_attrs={"data-ms-cat": "1"}),
            rx.text(project["title"], custom_attrs={"data-ms-title": "1"}),
            rx.text(project["tagline"], custom_attrs={"data-ms-tagline": "1"}),
            rx.text(preview_src, custom_attrs={"data-ms-img": "1"}),
            rx.text(github_url, custom_attrs={"data-ms-github": "1"}),
            rx.text(live_url, custom_attrs={"data-ms-live": "1"}),
            *[
                rx.text(h, custom_attrs={"data-ms-bullet": "1"})
                for h in project["highlights"]
            ],
            *[
                rx.text(t, custom_attrs={"data-ms-tag": "1"})
                for t in project["tags"]
            ],
            display="none",
            custom_attrs={"data-ms-store": project["id"]},
        ),
        spacing="3",
        align="start",
        class_name="mob-proj-card",
        custom_attrs={
            "data-mob-proj-card": str(idx),
            "data-mob-proj-cat": filter_key,
            "data-mob-proj-id": project["id"],
        },
    )


def _mobile_project_detail_sheet() -> rx.Component:
    """Native slide-up Bottom Sheet displaying full summary, 3 bullets, preview & links on mobile."""
    return rx.box(
        rx.box(
            rx.box(class_name="mobile-sheet-handle", custom_attrs={"aria-hidden": "true"}),
            rx.flex(
                rx.vstack(
                    rx.text(
                        "",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.14em",
                        color=styles.ACCENT,
                        custom_attrs={"data-mps-meta": "1"},
                    ),
                    rx.text(
                        "",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size="24px",
                        font_weight="500",
                        line_height="1.15",
                        color=styles.TEXT_PRIMARY,
                        custom_attrs={"data-mps-title": "1"},
                    ),
                    spacing="1",
                    align="start",
                    flex="1",
                    min_width="0",
                ),
                rx.el.button(
                    rx.icon("x", size=16),
                    type="button",
                    aria_label="Close project details",
                    class_name="mobile-sheet-close",
                    custom_attrs={"data-mps-close": "1"},
                ),
                justify="between",
                align="start",
                gap="12px",
                width="100%",
                padding_bottom="12px",
                border_bottom="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            rx.vstack(
                rx.box(
                    rx.image(
                        src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7",
                        alt="Project preview",
                        width="100%",
                        height="100%",
                        object_fit="contain",
                        display="block",
                        custom_attrs={"data-mps-img": "1"},
                    ),
                    width="100%",
                    aspect_ratio="16 / 10",
                    border_radius="14px",
                    overflow="hidden",
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    background="#0D1420",
                    padding="4px",
                ),
                rx.text(
                    "",
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_style="italic",
                    font_size="16px",
                    line_height="1.35",
                    color=styles.ACCENT,
                    custom_attrs={"data-mps-tagline": "1"},
                ),
                rx.text(
                    "",
                    class_name="body-pretty",
                    font_family=styles.FONT_SANS,
                    font_size="14px",
                    line_height="1.6",
                    color=styles.TEXT_SECONDARY,
                    custom_attrs={"data-mps-summary": "1"},
                ),
                rx.vstack(
                    spacing="2",
                    align="start",
                    width="100%",
                    custom_attrs={"data-mps-bullets": "1"},
                ),
                rx.flex(
                    wrap="wrap",
                    gap="6px",
                    width="100%",
                    custom_attrs={"data-mps-tags": "1"},
                ),
                rx.flex(
                    rx.link(
                        rx.flex(
                            rx.text("Live App", font_size="13px", font_weight="600"),
                            rx.icon("arrow-up-right", size=14),
                            align="center",
                            gap="6px",
                        ),
                        href="#",
                        is_external=True,
                        underline="none",
                        class_name="mob-proj-primary-btn btn-press",
                        custom_attrs={"data-mps-live": "1"},
                    ),
                    rx.link(
                        rx.flex(
                            rx.text("View on GitHub", font_size="13px", font_weight="600"),
                            rx.icon("arrow-up-right", size=14),
                            align="center",
                            gap="6px",
                        ),
                        href="#",
                        is_external=True,
                        underline="none",
                        class_name="mob-proj-sec-btn btn-press",
                        custom_attrs={"data-mps-github": "1"},
                    ),
                    align="center",
                    gap="10px",
                    width="100%",
                    padding_top="4px",
                ),
                spacing="3",
                align="start",
                width="100%",
                padding_top="14px",
                max_height="68vh",
                overflow_y="auto",
            ),
            class_name="mobile-sheet-panel",
            custom_attrs={"data-sheet-panel": "1"},
        ),
        class_name="mobile-sheet-backdrop",
        custom_attrs={
            "data-mob-proj-sheet": "1",
            "role": "dialog",
            "aria-modal": "true",
            "aria-label": "Project details",
            "aria-hidden": "true",
        },
    )


def _mobile_projects_view(total: int) -> rx.Component:
    """Mobile (<768px) Selected Work: scrollable category chips + 84vw horizontal snap-carousel."""
    return rx.box(
        rx.vstack(
            rx.vstack(
                rx.hstack(
                    rx.box(width="18px", height="1px", background=styles.ACCENT),
                    rx.text(
                        "04 · SELECTED WORK",
                        font_family=styles.FONT_MONO,
                        font_size="10.5px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    align="center",
                    spacing="2",
                ),
                rx.heading(
                    "Projects built to ",
                    rx.text.span(
                        "solve real problems.",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_style="italic",
                        font_weight="400",
                        color=styles.ACCENT,
                    ),
                    as_="h2",
                    font_family=styles.FONT_SANS,
                    font_size="27px",
                    font_weight="700",
                    line_height="1.1",
                    letter_spacing="-0.03em",
                    color=styles.TEXT_PRIMARY,
                ),
                spacing="2",
                align="start",
                width="100%",
            ),
            # Scrollable Category Filter Chips
            rx.flex(
                *[
                    rx.el.button(
                        f["label"],
                        type="button",
                        class_name="mob-filter-chip is-active" if idx == 0 else "mob-filter-chip",
                        custom_attrs={"data-mob-proj-filter": f["id"]},
                    )
                    for idx, f in enumerate(MOBILE_PROJECT_FILTERS)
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
            # 84vw Horizontal Snap-Carousel (next card peeks in from the right edge)
            rx.box(
                *[_mobile_project_card(project, idx, total) for idx, project in enumerate(PROJECTS)],
                class_name="mob-proj-track",
                custom_attrs={"data-mob-proj-track": "1"},
            ),
            # Pagination Indicator (01 / 11 + live dots)
            rx.flex(
                rx.text(
                    f"01 / {str(total).zfill(2)}",
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    font_weight="600",
                    color=styles.TEXT_SECONDARY,
                    custom_attrs={"data-mob-proj-counter": "1"},
                ),
                rx.flex(
                    *[
                        rx.el.span(
                            class_name="mob-proj-dot is-active" if idx == 0 else "mob-proj-dot",
                            custom_attrs={"data-mob-proj-dot": str(idx)},
                        )
                        for idx in range(total)
                    ],
                    align="center",
                    gap="5px",
                    custom_attrs={"data-mob-proj-dots": "1"},
                ),
                align="center",
                justify="center",
                gap="10px",
                width="100%",
                padding_top="2px",
            ),
            spacing="4",
            align="start",
            width="100%",
        ),
        max_width=styles.MAX_CONTENT_WIDTH,
        margin_x="auto",
        padding="18px",
        border_radius=styles.RADIUS_CARD,
        background=styles.BG_SURFACE,
        backdrop_filter="blur(18px)",
        border="1px solid",
        border_color=styles.BORDER_SURFACE,
        box_shadow=styles.SHADOW_CARD,
        class_name="glass-panel",
        width="100%",
        display=rx.breakpoints(initial="block", md="none"),
        custom_attrs={"data-mob-projects": "1"},
    )


def projects_section() -> rx.Component:
    """Render the Projects section (horizontal swipe carousel on mobile, sticky stacking deck on desktop)."""
    total = len(PROJECTS)

    header_card = rx.box(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.box(width="24px", height="1px", background=styles.ACCENT),
                    rx.text(
                        "04 · SELECTED WORK",
                        font_family=styles.FONT_MONO,
                        font_size="11.5px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    align="center",
                    spacing="3",
                ),
                rx.heading(
                    "Projects built to ",
                    rx.text.span(
                        "solve real problems.",
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_style="italic",
                        font_weight="400",
                        color=styles.ACCENT,
                    ),
                    as_="h2",
                    class_name="heading-balance",
                    font_family=styles.FONT_SANS,
                    font_size=rx.breakpoints(initial="32px", sm="40px", md="48px"),
                    font_weight="700",
                    line_height="1.05",
                    letter_spacing="-0.035em",
                    color=styles.TEXT_PRIMARY,
                ),
                spacing="3",
                align="start",
            ),
            rx.vstack(
                rx.text(
                    "Scroll down through the deck to step through each build — or jump directly to a project below.",
                    class_name="body-pretty",
                    font_family=styles.FONT_SANS,
                    font_size="14.5px",
                    line_height="1.65",
                    color=styles.TEXT_SECONDARY,
                ),
                rx.flex(
                    *[
                        rx.link(
                            rx.flex(
                                rx.text(
                                    project["index"],
                                    font_family=styles.FONT_MONO,
                                    font_size="11px",
                                    font_weight="600",
                                    opacity="0.75",
                                ),
                                rx.text(
                                    project["short_label"],
                                    font_size="12.5px",
                                    font_weight="500",
                                ),
                                align="center",
                                gap="6px",
                            ),
                            href=f"#project-{project['index']}",
                            class_name="jump-pill btn-press"
                            + (" is-active" if idx == 0 else ""),
                            custom_attrs={"data-pill-accent": project["accent_hex"]},
                            display="inline-flex",
                            align_items="center",
                            padding="6px 13px",
                            border_radius=styles.RADIUS_PILL,
                            background=styles.BG_SURFACE_INNER,
                            color=styles.TEXT_SECONDARY,
                            border="1px solid",
                            border_color=styles.BORDER_SUBTLE,
                            text_decoration="none",
                            _hover={"color": styles.TEXT_PRIMARY},
                        )
                        for idx, project in enumerate(PROJECTS)
                    ],
                    wrap="wrap",
                    gap="8px",
                    width="100%",
                ),
                spacing="4",
                align="start",
                width="100%",
            ),
            display="grid",
            grid_template_columns=rx.breakpoints(
                initial="1fr",
                lg="minmax(0, 0.92fr) minmax(0, 1.08fr)",
            ),
            gap=rx.breakpoints(initial="20px", lg="36px"),
            align_items="start",
            width="100%",
        ),
        padding=rx.breakpoints(initial="24px", md="36px"),
        border_radius=styles.RADIUS_CARD,
        background=styles.BG_SURFACE,
        backdrop_filter="blur(18px)",
        border="1px solid",
        border_color=styles.BORDER_SURFACE,
        box_shadow=styles.SHADOW_CARD,
        class_name="glass-panel",
        width="100%",
    )

    deck = rx.el.ol(
        *[_sticky_project_card(project, idx, total) for idx, project in enumerate(PROJECTS)],
        class_name="project-deck",
        data_sticky_deck="1",
    )

    extra_count = max(0, total - 8)
    see_more_btn = (
        rx.flex(
            rx.el.button(
                rx.text(
                    "See more projects",
                    font_family=styles.FONT_SANS,
                    font_size="13.5px",
                    font_weight="500",
                    custom_attrs={"data-proj-toggle-label": "1"},
                ),
                rx.box(
                    rx.text(
                        f"+{extra_count}",
                        font_family=styles.FONT_MONO,
                        font_size="11.5px",
                        font_weight="600",
                    ),
                    class_name="proj-ghost-count",
                    custom_attrs={"data-proj-toggle-badge": "1"},
                ),
                rx.box(
                    rx.icon("arrow-down", size=14),
                    class_name="ec-icon-down",
                    display="inline-flex",
                    align_items="center",
                ),
                rx.box(
                    rx.icon("arrow-up", size=14),
                    class_name="ec-icon-up",
                    display="inline-flex",
                    align_items="center",
                ),
                type="button",
                class_name="proj-ghost-btn btn-press",
                custom_attrs={
                    "data-proj-toggle": "1",
                    "data-proj-extra-count": str(extra_count),
                    "aria-expanded": "false",
                },
            ),
            justify="center",
            width="100%",
            padding_top="8px",
        )
        if extra_count > 0
        else rx.fragment()
    )

    case_modals = [
        _case_study_modal(project)
        for project in PROJECTS
        if project.get("case_study")
    ]

    return rx.el.section(
        _mobile_projects_view(total),
        rx.vstack(
            header_card,
            deck,
            see_more_btn,
            spacing="6",
            width="100%",
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            display=rx.breakpoints(initial="none", md="flex"),
        ),
        _mobile_project_detail_sheet(),
        *case_modals,
        id="projects",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
    )
