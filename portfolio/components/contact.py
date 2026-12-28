"""Enclosed 09 · CONTACT section (2-col editorial split + static-safe contact form) & minimalist footer."""

import reflex as rx

from portfolio import styles
from portfolio.data import CONTACT, FOOTER, PROFILE


def _contact_icon(name: str) -> rx.Component:
    """Render crisp inline brand/contact SVGs matching the Lucide stroke style."""
    if name == "linkedin":
        return rx.el.svg(
            rx.el.rect(x="2", y="2", width="20", height="20", rx="4", ry="4"),
            rx.el.line(x1="8", y1="11", x2="8", y2="16"),
            rx.el.line(x1="8", y1="8", x2="8", y2="8.01"),
            rx.el.line(x1="12", y1="16", x2="12", y2="11"),
            rx.el.path(d="M16 16v-3a2 2 0 0 0-4 0"),
            view_box="0 0 24 24",
            width="16",
            height="16",
            fill="none",
            stroke="currentColor",
            stroke_width="1.8",
            stroke_linecap="round",
            stroke_linejoin="round",
        )
    if name == "github":
        return rx.el.svg(
            rx.el.path(
                d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"
            ),
            rx.el.path(d="M9 18c-4.51 2-5-2-7-2"),
            view_box="0 0 24 24",
            width="16",
            height="16",
            fill="none",
            stroke="currentColor",
            stroke_width="1.8",
            stroke_linecap="round",
            stroke_linejoin="round",
        )
    return rx.icon(name, size=16)


def _contact_point_row(point: dict, idx: int) -> rx.Component:
    """Render one clickable contact point row (Email, LinkedIn, GitHub) with brand-tinted icon."""
    tone = point.get("tone", "email")
    badge_text = point.get("badge", "")
    return rx.link(
        rx.hstack(
            rx.box(
                _contact_icon(point["icon"]),
                width="42px",
                height="42px",
                border_radius="12px",
                display="inline-flex",
                align_items="center",
                justify_content="center",
                flex_shrink="0",
                class_name=f"contact-point-icon contact-icon-{tone}",
            ),
            rx.vstack(
                rx.hstack(
                    rx.text(
                        point["label"],
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.14em",
                        color=styles.TEXT_MUTED,
                    ),
                    (
                        rx.box(
                            rx.text(
                                badge_text,
                                font_family=styles.FONT_SANS,
                                font_size="10.5px",
                                font_weight="500",
                                color=styles.TEXT_SECONDARY,
                            ),
                            padding="2px 8px",
                            border_radius=styles.RADIUS_PILL,
                            background=styles.BG_SURFACE,
                            border="1px solid",
                            border_color=styles.BORDER_SUBTLE,
                            line_height="1.2",
                        )
                        if badge_text
                        else rx.fragment()
                    ),
                    align="center",
                    spacing="2",
                    flex_wrap="wrap",
                ),
                rx.text(
                    point["value"],
                    font_family=styles.FONT_SANS,
                    font_size="14.5px",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                    line_height="1.25",
                ),
                rx.text(
                    point["note"],
                    font_family=styles.FONT_SANS,
                    font_size="12.5px",
                    color=styles.TEXT_SECONDARY,
                    line_height="1.45",
                ),
                spacing="1",
                align="start",
                flex="1",
                min_width="0",
            ),
            rx.box(
                rx.icon("arrow-up-right", size=14),
                width="34px",
                height="34px",
                border_radius=styles.RADIUS_PILL,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
                color=styles.TEXT_SECONDARY,
                display="inline-flex",
                align_items="center",
                justify_content="center",
                flex_shrink="0",
                class_name="contact-arrow-circle",
            ),
            align="center",
            spacing="3",
            width="100%",
        ),
        href=point["href"],
        is_external=point["external"],
        underline="none",
        display="block",
        width="100%",
        padding_y="15px",
        border_top="none"
        if idx == 0
        else rx.color_mode_cond(
            light="1px solid rgba(198, 200, 193, 0.65)",
            dark="1px solid rgba(255, 255, 255, 0.08)",
        ),
        class_name="contact-point-row",
    )


def _contact_form_card(id_prefix: str = "", in_sheet: bool = False) -> rx.Component:
    """Render the static-compatible contact form card with leading field icons."""
    data = CONTACT
    name_id = f"{id_prefix}contact-name"
    email_id = f"{id_prefix}contact-email"
    subject_id = f"{id_prefix}contact-subject"
    message_id = f"{id_prefix}contact-message"
    return rx.box(
        rx.el.form(
            rx.vstack(
                # Name + Email 2-col row
                rx.grid(
                    rx.vstack(
                        rx.el.label(
                            "NAME",
                            html_for=name_id,
                            class_name="contact-field-label",
                        ),
                        rx.box(
                            rx.box(
                                rx.icon("user", size=14),
                                class_name="contact-input-icon",
                            ),
                            rx.el.input(
                                id=name_id,
                                name="name",
                                type="text",
                                auto_complete="name",
                                placeholder="Your name",
                                required=True,
                                class_name="contact-input contact-input-with-icon",
                            ),
                            position="relative",
                            width="100%",
                        ),
                        spacing="2",
                        align="start",
                        width="100%",
                    ),
                    rx.vstack(
                        rx.el.label(
                            "EMAIL",
                            html_for=email_id,
                            class_name="contact-field-label",
                        ),
                        rx.box(
                            rx.box(
                                rx.icon("mail", size=14),
                                class_name="contact-input-icon",
                            ),
                            rx.el.input(
                                id=email_id,
                                name="email",
                                type="email",
                                auto_complete="email",
                                placeholder="you@company.com",
                                required=True,
                                class_name="contact-input contact-input-with-icon",
                            ),
                            position="relative",
                            width="100%",
                        ),
                        spacing="2",
                        align="start",
                        width="100%",
                    ),
                    columns=rx.breakpoints(initial="1", sm="2"),
                    gap="14px",
                    width="100%",
                ),
                # Subject row
                rx.vstack(
                    rx.el.label(
                        "SUBJECT",
                        html_for=subject_id,
                        class_name="contact-field-label",
                    ),
                    rx.box(
                        rx.box(
                            rx.icon("tag", size=14),
                            class_name="contact-input-icon",
                        ),
                        rx.el.input(
                            id=subject_id,
                            name="subject",
                            type="text",
                            placeholder="Role, collaboration, or project inquiry",
                            required=True,
                            class_name="contact-input contact-input-with-icon",
                        ),
                        position="relative",
                        width="100%",
                    ),
                    spacing="2",
                    align="start",
                    width="100%",
                ),
                # Message textarea
                rx.vstack(
                    rx.el.label(
                        "MESSAGE",
                        html_for=message_id,
                        class_name="contact-field-label",
                    ),
                    rx.box(
                        rx.box(
                            rx.icon("message-square", size=14),
                            class_name="contact-input-icon contact-textarea-icon",
                        ),
                        rx.el.textarea(
                            id=message_id,
                            name="message",
                            rows=4 if in_sheet else 5,
                            placeholder="Tell me about the role, problem, or idea...",
                            required=True,
                            class_name="contact-input contact-input-with-icon contact-textarea",
                        ),
                        position="relative",
                        width="100%",
                    ),
                    spacing="2",
                    align="start",
                    width="100%",
                ),
                # Submit button
                rx.el.button(
                    rx.text(
                        "SEND MESSAGE",
                        font_family=styles.FONT_MONO,
                        font_size="12px",
                        font_weight="600",
                        letter_spacing="0.14em",
                    ),
                    rx.icon("arrow-right", size=15),
                    type="submit",
                    class_name="contact-submit-btn btn-press",
                    custom_attrs={"data-contact-submit": "1"},
                ),
                # Dynamic feedback banner (hidden until submitted)
                rx.text(
                    "",
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    color=styles.ACCENT,
                    text_align="center",
                    width="100%",
                    display="none",
                    custom_attrs={"data-contact-feedback": "1"},
                ),
                # Footer note with globe icon
                rx.hstack(
                    rx.icon("globe", size=13, color=styles.TEXT_MUTED),
                    rx.text(
                        data["form_footer"],
                        font_family=styles.FONT_SANS,
                        font_size="12px",
                        color=styles.TEXT_MUTED,
                    ),
                    align="center",
                    justify="center",
                    spacing="2",
                    width="100%",
                ),
                spacing="4",
                align="start",
                width="100%",
            ),
            custom_attrs={
                "data-contact-form": "1",
                "data-contact-email": PROFILE["email"],
                "data-contact-endpoint": data["form_endpoint"],
            },
        ),
        width="100%",
        padding=rx.breakpoints(initial="22px", md="28px"),
        border_radius="22px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        box_shadow=rx.color_mode_cond(
            light="0 16px 36px -12px rgba(20, 32, 29, 0.12)",
            dark="0 18px 40px -10px rgba(0, 0, 0, 0.45)",
        ),
    )


def _mobile_contact_view() -> rx.Component:
    """Compact mobile Contact (<768px): keeps headline + subtitle, email copy + Quick Message + 3 tiles."""
    data = CONTACT
    cv_url = data.get("cv_url", "").strip()

    cv_tile = (
        rx.link(
            rx.box(_contact_icon("file-text"), class_name="mob-contact-tile-icon"),
            rx.flex(
                rx.text("CV", font_family=styles.FONT_SANS, font_size="12px", font_weight="600"),
                rx.icon("arrow-up-right", size=11),
                align="center",
                gap="3px",
            ),
            href=cv_url,
            is_external=True,
            underline="none",
            class_name="mob-contact-tile btn-press",
        )
        if cv_url
        else rx.el.button(
            rx.box(_contact_icon("file-down"), class_name="mob-contact-tile-icon"),
            rx.flex(
                rx.text("CV", font_family=styles.FONT_SANS, font_size="12px", font_weight="600"),
                rx.icon("arrow-down", size=11),
                align="center",
                gap="3px",
            ),
            type="button",
            class_name="mob-contact-tile btn-press",
            custom_attrs={
                "data-mob-msg-open": "1",
                "data-mob-msg-subject": "CV / Resume Request",
            },
        )
    )

    return rx.vstack(
        rx.hstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 6px rgba(14, 122, 93, 0.14)",
                    dark="0 0 0 6px rgba(150, 207, 251, 0.16)",
                ),
            ),
            rx.text(
                data["kicker"],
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
            rx.el.span(data["headline_top"], display="block"),
            rx.el.span(
                f"{data['headline_mid']} ",
                rx.el.span(
                    rx.el.span(
                        data["headline_accent"],
                        class_name="dark-gradient-text",
                        color=styles.ACCENT,
                    ),
                    rx.el.svg(
                        rx.el.path(
                            d="M2 7 C52 2, 132 1, 198 6",
                            fill="none",
                            stroke="currentColor",
                            stroke_width="2.4",
                            stroke_linecap="round",
                            opacity="0.32",
                        ),
                        view_box="0 0 200 10",
                        preserve_aspect_ratio="none",
                        width="100%",
                        height="8",
                        style={
                            "position": "absolute",
                            "left": "0",
                            "bottom": "-2px",
                            "pointerEvents": "none",
                        },
                    ),
                    position="relative",
                    display="inline-block",
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_style="italic",
                    font_weight="400",
                    color=styles.ACCENT,
                    letter_spacing="-0.02em",
                    padding_bottom="4px",
                ),
                display="block",
            ),
            as_="h2",
            font_family=styles.FONT_SANS,
            font_size="32px",
            font_weight="700",
            line_height="1.12",
            letter_spacing="-0.03em",
            color=styles.TEXT_PRIMARY,
        ),
        rx.text(
            data["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            line_height="1.58",
            color=styles.TEXT_SECONDARY,
        ),
        rx.flex(
            rx.flex(
                rx.icon("mail", size=15, color=styles.TEXT_MUTED),
                rx.text(
                    PROFILE["email"],
                    font_family=styles.FONT_SANS,
                    font_size="13px",
                    font_weight="500",
                    color=styles.TEXT_PRIMARY,
                    white_space="nowrap",
                    overflow="hidden",
                    text_overflow="ellipsis",
                ),
                align="center",
                gap="8px",
                flex="1",
                min_width="0",
            ),
            rx.el.button(
                rx.icon("copy", size=12),
                rx.el.span("Copy", custom_attrs={"data-copy-label": "1"}),
                type="button",
                class_name="mob-copy-btn btn-press",
                custom_attrs={"data-copy-email": PROFILE["email"]},
            ),
            align="center",
            justify="between",
            gap="8px",
            width="100%",
            class_name="mob-email-copy-row",
        ),
        rx.el.button(
            rx.text(
                "Send a Quick Message",
                font_family=styles.FONT_SANS,
                font_size="14px",
                font_weight="600",
            ),
            rx.icon("arrow-right", size=15),
            type="button",
            class_name="mob-quick-msg-btn btn-press",
            custom_attrs={"data-mob-msg-open": "1"},
        ),
        rx.grid(
            rx.link(
                rx.box(_contact_icon("github"), class_name="mob-contact-tile-icon"),
                rx.flex(
                    rx.text("GitHub", font_family=styles.FONT_SANS, font_size="12px", font_weight="600"),
                    rx.icon("arrow-up-right", size=11),
                    align="center",
                    gap="3px",
                ),
                href=PROFILE["github_url"],
                is_external=True,
                underline="none",
                class_name="mob-contact-tile btn-press",
            ),
            rx.link(
                rx.box(_contact_icon("linkedin"), class_name="mob-contact-tile-icon"),
                rx.flex(
                    rx.text("LinkedIn", font_family=styles.FONT_SANS, font_size="12px", font_weight="600"),
                    rx.icon("arrow-up-right", size=11),
                    align="center",
                    gap="3px",
                ),
                href=PROFILE["linkedin_url"],
                is_external=True,
                underline="none",
                class_name="mob-contact-tile btn-press",
            ),
            cv_tile,
            columns="3",
            gap="10px",
            width="100%",
            padding_top="2px",
        ),
        rx.hstack(
            rx.icon("clock", size=12, color=styles.TEXT_MUTED),
            rx.text(
                data["reply_note"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                color=styles.TEXT_MUTED,
            ),
            align="center",
            justify="center",
            spacing="2",
            width="100%",
            padding_top="2px",
        ),
        spacing="3",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
    )


def _mobile_quick_message_sheet() -> rx.Component:
    """Slide-up Quick Message Bottom Sheet housing the full Name/Email/Subject/Message Formspree form."""
    return rx.box(
        rx.box(
            rx.box(class_name="mobile-sheet-handle", custom_attrs={"aria-hidden": "true"}),
            rx.flex(
                rx.vstack(
                    rx.text(
                        "QUICK MESSAGE",
                        font_family=styles.FONT_MONO,
                        font_size="10px",
                        font_weight="600",
                        letter_spacing="0.16em",
                        color=styles.ACCENT,
                    ),
                    rx.text(
                        "Send a message",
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
                    aria_label="Close message form",
                    class_name="mobile-sheet-close",
                    custom_attrs={"data-mob-msg-close": "1"},
                ),
                justify="between",
                align="center",
                width="100%",
                padding_bottom="12px",
                border_bottom="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            rx.box(
                _contact_form_card(id_prefix="mob-", in_sheet=True),
                width="100%",
                padding_top="14px",
                max_height="72vh",
                overflow_y="auto",
            ),
            class_name="mobile-sheet-panel",
            custom_attrs={"data-sheet-panel": "1"},
        ),
        class_name="mobile-sheet-backdrop",
        custom_attrs={
            "data-mob-msg-sheet": "1",
            "role": "dialog",
            "aria-modal": "true",
            "aria-label": "Send a quick message",
            "aria-hidden": "true",
        },
    )


def contact_section() -> rx.Component:
    """Render the enclosed 08 · CONTACT section."""
    data = CONTACT

    left_col = rx.vstack(
        # Kicker
        rx.hstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 6px rgba(82, 115, 106, 0.14)",
                    dark="0 0 0 7px rgba(139, 176, 166, 0.14)",
                ),
                flex_shrink="0",
            ),
            rx.text(
                data["kicker"],
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="600",
                letter_spacing="0.18em",
                color=styles.ACCENT,
            ),
            align="center",
            spacing="3",
        ),
        # Compact 2-line bold sans + italic serif accent headline with curved editorial underline
        rx.heading(
            rx.el.span(data["headline_top"], display="block"),
            rx.el.span(
                f"{data['headline_mid']} ",
                rx.el.span(
                    rx.el.span(
                        data["headline_accent"],
                        class_name="dark-gradient-text",
                        color=styles.ACCENT,
                    ),
                    rx.el.svg(
                        rx.el.path(
                            d="M2 7 C52 2, 132 1, 198 6",
                            fill="none",
                            stroke="currentColor",
                            stroke_width="2.4",
                            stroke_linecap="round",
                            opacity="0.32",
                        ),
                        view_box="0 0 200 10",
                        preserve_aspect_ratio="none",
                        width="100%",
                        height="8",
                        style={
                            "position": "absolute",
                            "left": "0",
                            "bottom": "-2px",
                            "pointerEvents": "none",
                        },
                    ),
                    position="relative",
                    display="inline-block",
                    font_family=styles.FONT_DISPLAY_SERIF,
                    font_style="italic",
                    font_weight="400",
                    color=styles.ACCENT,
                    letter_spacing="-0.02em",
                    padding_bottom="4px",
                ),
                display="block",
            ),
            as_="h2",
            font_family=styles.FONT_SANS,
            font_size=rx.breakpoints(initial="34px", sm="42px", md="48px"),
            font_weight="700",
            line_height="1.12",
            letter_spacing="-0.035em",
            color=styles.TEXT_PRIMARY,
            margin_top="4px",
        ),
        rx.text(
            data["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="15px",
            line_height="1.65",
            color=styles.TEXT_SECONDARY,
            max_width="460px",
            margin_top="6px",
        ),
        # Enclosed CONTACT POINTS card
        rx.box(
            rx.hstack(
                rx.text(
                    "CONTACT POINTS",
                    font_family=styles.FONT_MONO,
                    font_size="10.5px",
                    font_weight="600",
                    letter_spacing="0.14em",
                    color=styles.TEXT_MUTED,
                ),
                rx.box(
                    rx.text(
                        data["channels_badge"],
                        font_family=styles.FONT_MONO,
                        font_size="9.5px",
                        font_weight="600",
                        letter_spacing="0.12em",
                        color=styles.TEXT_SECONDARY,
                    ),
                    padding="3px 9px",
                    border_radius=styles.RADIUS_PILL,
                    background=styles.BG_SURFACE,
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                ),
                align="center",
                spacing="2",
                margin_bottom="6px",
            ),
            rx.vstack(
                *[_contact_point_row(pt, idx) for idx, pt in enumerate(data["points"])],
                spacing="0",
                width="100%",
            ),
            rx.hstack(
                rx.icon("clock", size=13, color=styles.TEXT_MUTED),
                rx.text(
                    data["reply_note"],
                    font_family=styles.FONT_SANS,
                    font_size="12px",
                    color=styles.TEXT_MUTED,
                ),
                align="center",
                spacing="2",
                width="100%",
                padding_top="12px",
                margin_top="2px",
                border_top=rx.color_mode_cond(
                    light="1px solid rgba(198, 200, 193, 0.65)",
                    dark="1px solid rgba(255, 255, 255, 0.08)",
                ),
            ),
            width="100%",
            padding=rx.breakpoints(initial="18px 18px 14px 18px", md="20px 22px 16px 22px"),
            margin_top="14px",
            border_radius="20px",
            background=styles.BG_SURFACE_INNER,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        spacing="3",
        align="start",
        width="100%",
    )

    return rx.el.section(
        rx.box(
            _mobile_contact_view(),
            rx.grid(
                left_col,
                _contact_form_card(),
                columns=rx.breakpoints(initial="1", lg="2"),
                gap=rx.breakpoints(initial="28px", lg="40px"),
                align_items="center",
                width="100%",
                display=rx.breakpoints(initial="none", md="grid"),
            ),
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="20px 18px", md="40px"),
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
        _mobile_quick_message_sheet(),
        id="contact",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
    )


def footer() -> rx.Component:
    """Render a full-bleed edge-to-edge constellation footer band."""
    data = FOOTER

    left_cta = rx.vstack(
        rx.text(
            data["kicker"],
            font_family=styles.FONT_MONO,
            font_size="11px",
            font_weight="500",
            letter_spacing="0.16em",
            color="rgba(239, 244, 242, 0.68)",
        ),
        rx.heading(
            rx.el.span(data["headline_top"], display="block"),
            rx.el.span(
                data["headline_accent"],
                display="inline-block",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_style="italic",
                font_weight="400",
                letter_spacing="-0.02em",
                padding_bottom="4px",
                class_name="footer-gradient-text",
            ),
            as_="h2",
            font_family=styles.FONT_SANS,
            font_size=rx.breakpoints(initial="40px", sm="46px", md="52px"),
            font_weight="700",
            line_height="1.10",
            letter_spacing="-0.035em",
            color="#F8FAFC",
            margin_top="4px",
        ),
        rx.text(
            data["bio"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="14.5px",
            line_height="1.65",
            color="rgba(239, 244, 242, 0.80)",
            max_width="410px",
            margin_top="8px",
        ),
        rx.link(
            rx.hstack(
                rx.text(
                    PROFILE["email"],
                    font_family=styles.FONT_SANS,
                    font_size="13.5px",
                    font_weight="500",
                ),
                rx.icon("arrow-right", size=14),
                align="center",
                spacing="2",
            ),
            href=f"mailto:{PROFILE['email']}",
            underline="none",
            class_name="footer-email-pill btn-press",
            margin_top="14px",
        ),
        spacing="2",
        align="start",
        width="100%",
    )

    nav_col = rx.vstack(
        rx.text(
            "NAVIGATE",
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.16em",
            color="rgba(239, 244, 242, 0.62)",
            margin_bottom="6px",
        ),
        *[
            rx.link(
                item["label"],
                href=item["href"],
                underline="none",
                class_name="footer-nav-link",
            )
            for item in data["navigate"]
        ],
        spacing="2",
        align="start",
    )

    reach_col = rx.vstack(
        rx.text(
            "REACH OUT",
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.16em",
            color="rgba(239, 244, 242, 0.62)",
            margin_bottom="6px",
        ),
        *[
            rx.link(
                item["label"],
                href=item["href"],
                is_external=item["external"],
                underline="none",
                class_name="footer-nav-link",
            )
            for item in data["reach_out"]
        ],
        spacing="2",
        align="start",
    )

    status_col = rx.vstack(
        rx.text(
            "STATUS",
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.16em",
            color="rgba(239, 244, 242, 0.62)",
            margin_bottom="6px",
        ),
        rx.hstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                class_name="footer-status-dot",
                flex_shrink="0",
            ),
            rx.text(
                data["status_label"],
                font_family=styles.FONT_SANS,
                font_size="13.5px",
                font_weight="600",
                color="#F8FAFC",
                white_space="nowrap",
            ),
            align="center",
            spacing="2",
        ),
        rx.text(
            data["location"],
            font_family=styles.FONT_SANS,
            font_size="13.5px",
            color="rgba(239, 244, 242, 0.80)",
            margin_top="4px",
        ),
        rx.text(
            "GMT+6",
            font_family=styles.FONT_MONO,
            font_size="12.5px",
            color="rgba(239, 244, 242, 0.76)",
            custom_attrs={"data-dhaka-clock": "1"},
        ),
        spacing="2",
        align="start",
    )

    right_directory = rx.grid(
        nav_col,
        reach_col,
        status_col,
        columns=rx.breakpoints(initial="2", sm="3"),
        gap=rx.breakpoints(initial="24px", md="32px"),
        align_items="start",
        width="100%",
        display=rx.breakpoints(initial="none", md="grid"),
    )

    section_count = len(data["navigate"])
    mobile_quick_nav = rx.box(
        rx.el.button(
            rx.hstack(
                rx.text(
                    "Quick Navigate",
                    font_family=styles.FONT_SANS,
                    font_size="14.5px",
                    font_weight="600",
                    color="#F8FAFC",
                ),
                rx.text(
                    f"· {section_count} Sections",
                    font_family=styles.FONT_SANS,
                    font_size="14px",
                    font_weight="400",
                    color="rgba(239, 244, 242, 0.62)",
                ),
                align="center",
                spacing="2",
            ),
            rx.box(
                rx.icon("chevron-down", size=18, color="rgba(239, 244, 242, 0.72)"),
                class_name="mob-acc-chevron",
            ),
            type="button",
            class_name="mob-acc-trigger mob-footer-nav-trigger",
            custom_attrs={
                "data-mob-acc-btn": "1",
                "aria-expanded": "false",
            },
        ),
        rx.box(
            rx.vstack(
                rx.grid(
                    *[
                        rx.link(
                            item["label"],
                            href=item["href"],
                            underline="none",
                            class_name="footer-nav-link mob-footer-nav-item",
                        )
                        for item in data["navigate"]
                    ],
                    columns="2",
                    gap="10px 16px",
                    width="100%",
                ),
                rx.box(
                    width="100%",
                    height="1px",
                    background="rgba(239, 244, 242, 0.12)",
                    margin_y="4px",
                ),
                rx.flex(
                    *[
                        rx.link(
                            item["label"],
                            href=item["href"],
                            is_external=item["external"],
                            underline="none",
                            class_name="mob-footer-reach-pill",
                        )
                        for item in data["reach_out"]
                    ],
                    wrap="wrap",
                    gap="8px",
                    width="100%",
                ),
                rx.hstack(
                    rx.box(
                        width="7px",
                        height="7px",
                        border_radius=styles.RADIUS_PILL,
                        class_name="footer-status-dot",
                        flex_shrink="0",
                    ),
                    rx.text(
                        f"{data['status_label']} · {data['location']}",
                        font_family=styles.FONT_SANS,
                        font_size="12px",
                        color="rgba(239, 244, 242, 0.74)",
                    ),
                    align="center",
                    spacing="2",
                    margin_top="2px",
                ),
                spacing="3",
                align="start",
                width="100%",
            ),
            class_name="mob-acc-body mob-footer-nav-body is-collapsed",
            custom_attrs={"data-mob-acc-body": "1"},
        ),
        class_name="mob-acc-wrap mob-footer-nav-wrap",
        width="100%",
        display=rx.breakpoints(initial="block", md="none"),
    )

    bottom_bar = rx.flex(
        rx.text(
            data["copyright"],
            font_family=styles.FONT_SANS,
            font_size="12px",
            color="rgba(239, 244, 242, 0.60)",
        ),
        rx.text(
            data["credit"],
            font_family=styles.FONT_SANS,
            font_size="12px",
            color="rgba(239, 244, 242, 0.60)",
        ),
        rx.link(
            rx.hstack(
                rx.text(
                    "Back to top",
                    font_family=styles.FONT_MONO,
                    font_size="11.5px",
                    font_weight="500",
                ),
                rx.box(
                    rx.icon("arrow-up", size=13),
                    width="30px",
                    height="30px",
                    border_radius=styles.RADIUS_PILL,
                    border="1px solid rgba(148, 163, 184, 0.22)",
                    display="inline-flex",
                    align_items="center",
                    justify_content="center",
                    class_name="footer-top-circle",
                ),
                align="center",
                spacing="2",
            ),
            href="#home",
            underline="none",
            class_name="footer-top-link",
        ),
        justify="between",
        align="center",
        wrap="wrap",
        gap="14px",
        width="100%",
        padding_top="22px",
        margin_top=rx.breakpoints(initial="28px", md="64px"),
        border_top="1px solid rgba(148, 163, 184, 0.12)",
        position="relative",
        z_index="2",
    )

    return rx.el.footer(
        # Full-bleed ambient constellation mesh background
        rx.el.canvas(
            custom_attrs={"data-footer-mesh": "1", "aria-hidden": "true"},
            class_name="footer-mesh-canvas",
        ),
        rx.box(
            rx.grid(
                left_cta,
                right_directory,
                mobile_quick_nav,
                gap=rx.breakpoints(initial="26px", lg="48px"),
                align_items="start",
                class_name="footer-main-grid",
                width="100%",
            ),
            bottom_bar,
            max_width=styles.MAX_CONTENT_WIDTH,
            margin_x="auto",
            padding=rx.breakpoints(initial="52px 20px 104px 20px", md="96px 24px 32px 24px"),
            position="relative",
            z_index="2",
            width="100%",
        ),
        width="100%",
        position="relative",
        z_index="2",
        overflow="hidden",
        class_name="footer-band",
    )
