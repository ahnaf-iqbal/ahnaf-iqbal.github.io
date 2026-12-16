"""Centralized design tokens (colors, typography, spacing, enclosed surfaces) for Light & Dark mode."""

import reflex as rx

# Typography
FONT_SANS = "'Geist', -apple-system, BlinkMacSystemFont, sans-serif"
FONT_MONO = "'Geist Mono', ui-monospace, SFMono-Regular, monospace"
FONT_DISPLAY_SERIF = "'Newsreader', Georgia, serif"

# Motion
EASE_OUT = "cubic-bezier(0.22, 1, 0.36, 1)"
TRANSITION_STANDARD = f"all 300ms {EASE_OUT}"

# Layout & Radius tokens (nested radius: outer 24px - 12px padding = 12px inner)
MAX_CONTENT_WIDTH = "1200px"
RADIUS_CARD = "24px"
RADIUS_INNER = "12px"
RADIUS_TAG = "8px"
RADIUS_PILL = "9999px"

# 3-Tier Surface & Border Tokens (Distinct Semi-Glass Alabaster Containers over Sage-Mist Canvas & Pine-Slate Dark Mode)
BG_PAGE = rx.color_mode_cond(light="#D6E2CE", dark="#1C2832")
BG_SURFACE = rx.color_mode_cond(
    light="rgba(248, 247, 243, 0.78)",
    dark="rgba(19, 29, 38, 0.88)",
)
BG_SURFACE_INNER = rx.color_mode_cond(
    light="rgba(255, 254, 251, 0.76)",
    dark="rgba(255, 255, 255, 0.03)",
)
BG_NAV_GLASS = rx.color_mode_cond(
    light="rgba(248, 247, 243, 0.78)",
    dark="rgba(19, 29, 38, 0.86)",
)

BORDER_SURFACE = rx.color_mode_cond(
    light="rgba(76, 92, 78, 0.24)",
    dark="rgba(255, 255, 255, 0.09)",
)
BORDER_SUBSECTION = rx.color_mode_cond(
    light="#113728",
    dark="rgba(148, 184, 174, 0.34)",
)
BORDER_SUBTLE = rx.color_mode_cond(
    light="rgba(198, 200, 193, 0.72)",
    dark="rgba(255, 255, 255, 0.09)",
)
BORDER_STRONG = rx.color_mode_cond(
    light="#B5B8AF",
    dark="rgba(164, 194, 186, 0.24)",
)

TEXT_PRIMARY = rx.color_mode_cond(light="#141918", dark="#EFF3F2")
TEXT_SECONDARY = rx.color_mode_cond(light="#525E5B", dark="#8A9693")
TEXT_MUTED = rx.color_mode_cond(light="#667370", dark="#6B7875")

ACCENT = rx.color_mode_cond(light="#0E7A5D", dark="#96CFFB")
ACCENT_GRADIENT = rx.color_mode_cond(
    light="#0E7A5D",
    dark="linear-gradient(90deg, #C4B5FD 0%, #96CFFB 50%, #67E8F9 100%)",
)
ACCENT_SOLID_BG = rx.color_mode_cond(
    light="#0E7A5D",
    dark="linear-gradient(90deg, #C4B5FD 0%, #96CFFB 50%, #67E8F9 100%)",
)
ACCENT_SOLID_HOVER = rx.color_mode_cond(
    light="#0B664D",
    dark="linear-gradient(90deg, #D2C6FE 0%, #A9DAFC 50%, #83EEFA 100%)",
)
ACCENT_SOLID_TEXT = rx.color_mode_cond(light="#F7F9F8", dark="#0B1220")
ACCENT_TINT = rx.color_mode_cond(
    light="rgba(222, 217, 211, 0.74)",
    dark="rgba(150, 207, 251, 0.12)",
)
ACCENT_BORDER = rx.color_mode_cond(
    light="rgba(186, 179, 170, 0.72)",
    dark="rgba(150, 207, 251, 0.28)",
)

BUTTON_SECONDARY_BG = rx.color_mode_cond(
    light="rgba(255, 254, 251, 0.76)",
    dark="rgba(255, 255, 255, 0.05)",
)
BUTTON_SECONDARY_BORDER = rx.color_mode_cond(
    light="#C9CBC3",
    dark="rgba(255, 255, 255, 0.14)",
)
BUTTON_SECONDARY_HOVER = rx.color_mode_cond(
    light="rgba(255, 255, 255, 0.94)",
    dark="rgba(255, 255, 255, 0.10)",
)
SHADOW_NAV = rx.color_mode_cond(
    light="0 12px 32px -6px rgba(20, 32, 29, 0.10), inset 0 1px 0 rgba(255, 255, 255, 0.88)",
    dark="0 14px 36px -6px rgba(0, 0, 0, 0.58), inset 0 1px 0 rgba(255, 255, 255, 0.08)",
)
SHADOW_CARD = rx.color_mode_cond(
    light="0 16px 38px -10px rgba(20, 32, 29, 0.10), inset 0 1px 0 rgba(255, 255, 255, 0.88)",
    dark="0 18px 42px -8px rgba(0, 0, 0, 0.52), inset 0 1px 0 rgba(255, 255, 255, 0.07)",
)
