"""Main Reflex application entrypoint for Md. Ahnaf Iqbal's portfolio."""

import reflex as rx

from portfolio import styles
from portfolio.components import (
    about_section,
    contact_section,
    education_section,
    experience_section,
    extracurricular_section,
    footer,
    hero,
    hobbies_section,
    intro_splash,
    mobile_dock,
    navbar,
    projects_section,
    skills_section,
)
from portfolio.components.hero_doodles import hero_doodles
from portfolio.data import PROFILE


def index() -> rx.Component:
    """Render the portfolio homepage with enclosed sections over a contrasting canvas."""
    return rx.box(
        rx.link(
            "Skip to main content",
            href="#main-content",
            class_name="skip-link",
        ),
        intro_splash(),
        navbar(),
        hero_doodles(),
        rx.el.main(
            hero(),
            experience_section(),
            extracurricular_section(),
            education_section(),
            projects_section(),
            skills_section(),
            hobbies_section(),
            about_section(),
            contact_section(),
            id="main-content",
            position="relative",
            z_index="3",
            display="flex",
            flex_direction="column",
            gap="24px",
            padding_bottom="36px",
        ),
        footer(),
        mobile_dock(),
        rx.script(src="/interactions.js?v=23"),
        rx.script(src="/project_demos.js?v=27"),
        class_name=rx.color_mode_cond(light="canvas-light", dark="canvas-dark"),
        min_height="100vh",
        width="100%",
        background_color=styles.BG_PAGE,
        color=styles.TEXT_PRIMARY,
        font_family=styles.FONT_SANS,
        overflow_x="clip",
    )


app = rx.App(
    enable_state=False,
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500;600&family=Geist:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;1,6..72,400;1,6..72,500&display=swap",
        "/custom.css",
    ],
    head_components=[
        rx.el.link(rel="icon", type="image/png", sizes="192x192", href="/favicon.png?v=2"),
        rx.el.link(rel="shortcut icon", href="/favicon.ico?v=2"),
        rx.el.link(rel="apple-touch-icon", href="/favicon.png?v=2"),
    ],
)
app.add_page(
    index,
    title=PROFILE["page_title"],
    description=PROFILE["page_description"],
    image="/favicon.png",
)
