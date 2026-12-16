"""Full-screen cinematic landing intro overlay with volumetric ray of light."""

import reflex as rx

from portfolio import styles


def _word(text: str, extra_class: str) -> rx.Component:
    return rx.el.span(
        text,
        class_name=f"intro-word {extra_class}",
    )


def intro_splash() -> rx.Component:
    """Render the ~1.5s landing splash matching the volumetric sage-ray mockup."""
    motes = [
        ("16%", "22%", "2.5px", "0.18s"),
        ("25%", "31%", "2px", "0.26s"),
        ("33%", "37%", "3px", "0.22s"),
        ("42%", "48%", "2px", "0.34s"),
        ("55%", "57%", "2.5px", "0.30s"),
        ("66%", "67%", "3px", "0.38s"),
        ("74%", "74%", "2px", "0.42s"),
    ]

    return rx.el.div(
        # Volumetric diagonal ray-of-light stage (top-left -> bottom-right)
        rx.el.div(
            rx.el.div(class_name="intro-ray-wide"),
            rx.el.div(class_name="intro-ray-core"),
            rx.el.div(class_name="intro-ray-shaft-a"),
            rx.el.div(class_name="intro-ray-shaft-b"),
            rx.el.div(class_name="intro-ray-bloom"),
            *[
                rx.el.span(
                    class_name="intro-mote",
                    style={
                        "left": left,
                        "top": top,
                        "width": size,
                        "height": size,
                        "animationDelay": delay,
                    },
                )
                for left, top, size, delay in motes
            ],
            class_name="intro-rays-stage",
            custom_attrs={"aria-hidden": "true"},
        ),
        # Subtle atmospheric film vignette
        rx.el.div(
            class_name="intro-vignette",
            custom_attrs={"aria-hidden": "true"},
        ),
        # Center typography lockup
        rx.el.div(
            rx.el.p(
                "AHNAF IQBAL",
                class_name="intro-kicker",
                style={"fontFamily": styles.FONT_SANS},
            ),
            rx.el.div(
                rx.el.div(
                    _word("Turning", "intro-w1"),
                    _word("Ideas", "intro-w2"),
                    _word("Into", "intro-w3"),
                    class_name="intro-line",
                ),
                rx.el.div(
                    _word("Reality.", "intro-w4 intro-word-accent"),
                    class_name="intro-line",
                ),
                class_name="intro-headline",
                style={"fontFamily": styles.FONT_DISPLAY_SERIF},
            ),
            rx.el.p(
                "Designing systems for the real world",
                class_name="intro-subtitle",
                style={"fontFamily": styles.FONT_SANS},
            ),
            class_name="intro-content",
        ),
        # Understated tap-to-skip cue
        rx.el.span(
            "TAP TO SKIP",
            class_name="intro-skip-hint",
            style={"fontFamily": styles.FONT_MONO},
        ),
        id="intro-splash",
        class_name="intro-splash-screen",
        custom_attrs={
            "data-intro-splash": "1",
            "role": "button",
            "tabIndex": "0",
            "aria-label": "Skip intro animation",
        },
    )
