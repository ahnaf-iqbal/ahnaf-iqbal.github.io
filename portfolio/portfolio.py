"""Main Reflex application entrypoint for Md. Ahnaf Iqbal's portfolio."""

import json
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
        rx.script(src="/interactions.js?v=28"),
        rx.script(src="/project_demos.js?v=27"),
        class_name=rx.color_mode_cond(light="canvas-light", dark="canvas-dark"),
        min_height="100vh",
        width="100%",
        background_color=styles.BG_PAGE,
        color=styles.TEXT_PRIMARY,
        font_family=styles.FONT_SANS,
        overflow_x="clip",
    )


_SITE_URL = "https://ahnafiqbal.dev/"
_OG_IMAGE_URL = "https://ahnafiqbal.dev/og-banner.jpg"
_PERSON_SCHEMA = json.dumps(
    {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": PROFILE["full_name"],
        "alternateName": "Ahnaf Iqbal",
        "url": _SITE_URL,
        "image": _OG_IMAGE_URL,
        "jobTitle": "AI, Computer Vision & R&D Engineer",
        "alumniOf": {
            "@type": "CollegeOrUniversity",
            "name": "BRAC University",
        },
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Dhaka",
            "addressCountry": "BD",
        },
        "sameAs": [
            PROFILE["github_url"],
            PROFILE["linkedin_url"],
        ],
    }
)

app = rx.App(
    enable_state=False,
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500;600&family=Geist:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;1,6..72,400;1,6..72,500&display=swap",
        "/custom.css",
    ],
    head_components=[
        rx.el.link(rel="canonical", href=_SITE_URL),
        rx.el.link(rel="icon", type="image/png", sizes="192x192", href="/favicon.png?v=2"),
        rx.el.link(rel="shortcut icon", href="/favicon.ico?v=2"),
        rx.el.link(rel="apple-touch-icon", href="/favicon.png?v=2"),
        rx.el.meta(property="og:type", content="website"),
        rx.el.meta(property="og:url", content=_SITE_URL),
        rx.el.meta(property="og:title", content=PROFILE["page_title"]),
        rx.el.meta(property="og:description", content=PROFILE["page_description"]),
        rx.el.meta(property="og:image", content=_OG_IMAGE_URL),
        rx.el.meta(property="og:image:type", content="image/jpeg"),
        rx.el.meta(property="og:image:width", content="1024"),
        rx.el.meta(property="og:image:height", content="576"),
        rx.el.meta(name="twitter:card", content="summary_large_image"),
        rx.el.meta(name="twitter:title", content=PROFILE["page_title"]),
        rx.el.meta(name="twitter:description", content=PROFILE["page_description"]),
        rx.el.meta(name="twitter:image", content=_OG_IMAGE_URL),
        rx.el.script(_PERSON_SCHEMA, type="application/ld+json"),
    ],
)
app.add_page(
    index,
    title=PROFILE["page_title"],
    description=PROFILE["page_description"],
    image=_OG_IMAGE_URL,
)
