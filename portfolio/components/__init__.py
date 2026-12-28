"""Reusable portfolio UI components."""

from portfolio.components.about import about_section
from portfolio.components.contact import contact_section, footer
from portfolio.components.education import education_section
from portfolio.components.experience import experience_section
from portfolio.components.extracurricular import extracurricular_section
from portfolio.components.hero import hero
from portfolio.components.hobbies import hobbies_section
from portfolio.components.intro_splash import intro_splash
from portfolio.components.mobile_dock import mobile_dock
from portfolio.components.music import music_section
from portfolio.components.navbar import navbar
from portfolio.components.photography import photography_section
from portfolio.components.projects import projects_section
from portfolio.components.section_shell import section_shell
from portfolio.components.skills_certs import (
    certifications_section,
    skills_section,
)

__all__ = [
    "intro_splash",
    "mobile_dock",
    "navbar",
    "hero",
    "about_section",
    "contact_section",
    "footer",
    "projects_section",
    "skills_section",
    "certifications_section",
    "photography_section",
    "music_section",
    "hobbies_section",
    "experience_section",
    "education_section",
    "extracurricular_section",
    "section_shell",
]
