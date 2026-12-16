"""Hand-drawn animated editorial cartoon doodles for the Hero section margins."""

import reflex as rx


def _top_left_doodles() -> rx.Component:
    """Hanging glowing lightbulb + fluffy cloud in the top-left Hero margin."""
    return rx.box(
        # Hanging Lightbulb
        rx.el.svg(
            # Cord
            rx.el.line(x1="50", y1="0", x2="50", y2="112", class_name="doodle-stroke", stroke_width="1.8"),
            # Glow halo behind bulb
            rx.el.circle(cx="50", cy="148", r="24", class_name="doodle-bulb-halo"),
            # Warm glow rays
            rx.el.g(
                rx.el.line(x1="50", y1="180", x2="50", y2="188"),
                rx.el.line(x1="22", y1="148", x2="14", y2="148"),
                rx.el.line(x1="78", y1="148", x2="86", y2="148"),
                rx.el.line(x1="29", y1="128", x2="23", y2="122"),
                rx.el.line(x1="71", y1="128", x2="77", y2="122"),
                rx.el.line(x1="29", y1="168", x2="23", y2="174"),
                rx.el.line(x1="71", y1="168", x2="77", y2="174"),
                class_name="doodle-bulb-rays",
                stroke_width="1.6",
                stroke_linecap="round",
            ),
            # Socket cap
            rx.el.rect(x="42", y="112", width="16", height="11", rx="3", class_name="doodle-metal doodle-stroke", stroke_width="1.7"),
            rx.el.line(x1="43", y1="116", x2="57", y2="116", class_name="doodle-stroke", stroke_width="1.2"),
            rx.el.line(x1="43", y1="119", x2="57", y2="119", class_name="doodle-stroke", stroke_width="1.2"),
            # Glass bulb body
            rx.el.path(
                d="M42 123 C33 130, 31 144, 36 155 C39 162, 43 166, 50 166 C57 166, 61 162, 64 155 C69 144, 67 130, 58 123 Z",
                class_name="doodle-bulb-fill doodle-stroke",
                stroke_width="1.8",
                stroke_linejoin="round",
            ),
            # Inner filament
            rx.el.path(
                d="M46 125 L46 144 C46 148, 50 148, 50 144 C50 148, 54 148, 54 144 L54 125",
                fill="none",
                class_name="doodle-stroke",
                stroke_width="1.3",
                stroke_linecap="round",
                opacity="0.72",
            ),
            view_box="0 0 100 196",
            width="92",
            height="182",
            class_name="doodle-sway-bulb",
        ),
        # Hanging Fluffy Cloud
        rx.el.svg(
            # Cord
            rx.el.line(x1="58", y1="0", x2="58", y2="74", class_name="doodle-stroke", stroke_width="1.6"),
            # Cloud silhouette
            rx.el.path(
                d="M24 106 C15 106, 10 99, 12 91 C14 84, 21 81, 27 83 C31 73, 42 68, 53 72 C60 66, 74 68, 79 78 C88 78, 95 85, 94 94 C93 102, 86 106, 78 106 Z",
                class_name="doodle-cloud-fill doodle-stroke",
                stroke_width="1.8",
                stroke_linejoin="round",
            ),
            # Subtle inner puff detail
            rx.el.path(
                d="M28 100 C34 103, 44 103, 50 100",
                fill="none",
                class_name="doodle-stroke",
                stroke_width="1.2",
                stroke_linecap="round",
                opacity="0.35",
            ),
            view_box="0 0 108 118",
            width="102",
            height="112",
            class_name="doodle-sway-cloud",
            style={"marginLeft": "-22px"},
        ),
        class_name="hero-doodle-tl",
        aria_hidden="true",
    )


def _top_right_doodles() -> rx.Component:
    """Hanging potted trailing plant + hanging microchip in the top-right Hero margin."""
    return rx.box(
        # Hanging Potted Plant
        rx.el.svg(
            # Top cord + macrame triangle ropes
            rx.el.line(x1="60", y1="0", x2="60", y2="44", class_name="doodle-stroke", stroke_width="1.6"),
            rx.el.line(x1="60", y1="44", x2="36", y2="104", class_name="doodle-stroke", stroke_width="1.4"),
            rx.el.line(x1="60", y1="44", x2="84", y2="104", class_name="doodle-stroke", stroke_width="1.4"),
            rx.el.line(x1="60", y1="44", x2="60", y2="104", class_name="doodle-stroke", stroke_width="1.2", opacity="0.65"),
            # Foliage behind pot
            rx.el.path(
                d="M60 102 C50 86, 36 82, 26 90 C36 96, 48 102, 60 102 Z",
                class_name="doodle-leaf-fill doodle-stroke",
                stroke_width="1.5",
            ),
            rx.el.path(
                d="M60 102 C70 84, 86 80, 96 89 C84 96, 72 102, 60 102 Z",
                class_name="doodle-leaf-fill doodle-stroke",
                stroke_width="1.5",
            ),
            rx.el.path(
                d="M60 100 C54 80, 56 68, 63 62 C68 72, 68 86, 60 100 Z",
                class_name="doodle-leaf-fill doodle-stroke",
                stroke_width="1.5",
            ),
            # Terracotta/Ceramic Pot
            rx.el.path(
                d="M36 104 L84 104 L78 134 C77 137, 74 139, 70 139 L50 139 C46 139, 43 137, 42 134 Z",
                class_name="doodle-pot-fill doodle-stroke",
                stroke_width="1.8",
                stroke_linejoin="round",
            ),
            rx.el.rect(x="33", y="99", width="54", height="8", rx="3", class_name="doodle-pot-fill doodle-stroke", stroke_width="1.7"),
            # Trailing vines & leaves (left + right)
            rx.el.path(
                d="M40 107 C24 124, 24 150, 32 170",
                fill="none",
                class_name="doodle-stroke",
                stroke_width="1.5",
                stroke_linecap="round",
            ),
            rx.el.ellipse(cx="26", cy="126", rx="6", ry="3.5", transform="rotate(-28 26 126)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.ellipse(cx="33", cy="144", rx="6", ry="3.5", transform="rotate(24 33 144)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.ellipse(cx="25", cy="158", rx="5.5", ry="3.2", transform="rotate(-22 25 158)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.ellipse(cx="34", cy="171", rx="5", ry="3", transform="rotate(18 34 171)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.path(
                d="M80 107 C94 126, 94 150, 84 166",
                fill="none",
                class_name="doodle-stroke",
                stroke_width="1.5",
                stroke_linecap="round",
            ),
            rx.el.ellipse(cx="92", cy="126", rx="6", ry="3.5", transform="rotate(26 92 126)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.ellipse(cx="86", cy="144", rx="6", ry="3.5", transform="rotate(-22 86 144)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            rx.el.ellipse(cx="92", cy="158", rx="5.5", ry="3.2", transform="rotate(20 92 158)", class_name="doodle-leaf-fill doodle-stroke", stroke_width="1.4"),
            view_box="0 0 120 184",
            width="106",
            height="164",
            class_name="doodle-sway-plant",
        ),
        # Hanging Microchip / AI IC
        rx.el.svg(
            # Long hanging cord
            rx.el.line(x1="36", y1="0", x2="36", y2="152", class_name="doodle-stroke", stroke_width="1.6"),
            # Chip pins (top, bottom, left, right)
            rx.el.g(
                rx.el.line(x1="24", y1="152", x2="24", y2="160"),
                rx.el.line(x1="32", y1="152", x2="32", y2="160"),
                rx.el.line(x1="40", y1="152", x2="40", y2="160"),
                rx.el.line(x1="48", y1="152", x2="48", y2="160"),
                rx.el.line(x1="24", y1="196", x2="24", y2="204"),
                rx.el.line(x1="32", y1="196", x2="32", y2="204"),
                rx.el.line(x1="40", y1="196", x2="40", y2="204"),
                rx.el.line(x1="48", y1="196", x2="48", y2="204"),
                rx.el.line(x1="10", y1="166", x2="18", y2="166"),
                rx.el.line(x1="10", y1="174", x2="18", y2="174"),
                rx.el.line(x1="10", y1="182", x2="18", y2="182"),
                rx.el.line(x1="10", y1="190", x2="18", y2="190"),
                rx.el.line(x1="54", y1="166", x2="62", y2="166"),
                rx.el.line(x1="54", y1="174", x2="62", y2="174"),
                rx.el.line(x1="54", y1="182", x2="62", y2="182"),
                rx.el.line(x1="54", y1="190", x2="62", y2="190"),
                class_name="doodle-stroke",
                stroke_width="1.6",
                stroke_linecap="round",
            ),
            # Outer IC body
            rx.el.rect(x="18", y="160", width="36", height="36", rx="4", class_name="doodle-chip-fill doodle-stroke", stroke_width="1.8"),
            # Inner silicon die + pulsing core dot
            rx.el.rect(x="26", y="168", width="20", height="20", rx="2.5", class_name="doodle-chip-core doodle-stroke", stroke_width="1.4"),
            rx.el.circle(cx="36", cy="178", r="3", class_name="doodle-chip-pulse"),
            view_box="0 0 72 212",
            width="64",
            height="190",
            class_name="doodle-sway-chip",
            style={"marginLeft": "-24px"},
        ),
        class_name="hero-doodle-tr",
        aria_hidden="true",
    )


def _bottom_left_coder() -> rx.Component:
    """Bearded developer with glasses & headphones typing on a laptop — cropped cleanly at the table surface."""
    return rx.box(
        rx.el.svg(
            # Subtle floating code sparks above laptop
            rx.el.g(
                rx.el.text("< />", x="134", y="52", font_size="10", font_family="Geist Mono, monospace", class_name="doodle-spark-text"),
                rx.el.circle(cx="116", cy="66", r="2.2", class_name="doodle-spark-dot"),
                rx.el.circle(cx="166", cy="46", r="1.8", class_name="doodle-spark-dot"),
                class_name="doodle-code-sparks",
            ),
            # Animated upper body + head group (gentle typing bob)
            rx.el.g(
                # Chair backrest peek behind shoulders
                rx.el.path(
                    d="M32 96 C26 96, 23 102, 24 114 L26 146 L42 146 L40 96 Z",
                    class_name="doodle-metal doodle-stroke",
                    stroke_width="1.7",
                    stroke_linejoin="round",
                ),
                # Hoodie torso & back
                rx.el.path(
                    d="M42 88 C36 96, 36 122, 40 146 L94 146 C96 126, 94 102, 82 88 Z",
                    class_name="doodle-hoodie-fill doodle-stroke",
                    stroke_width="1.9",
                    stroke_linejoin="round",
                ),
                # Hoodie collar / hood fold
                rx.el.path(
                    d="M44 86 C52 94, 72 94, 80 86 C76 78, 48 78, 44 86 Z",
                    class_name="doodle-hoodie-shade doodle-stroke",
                    stroke_width="1.6",
                    stroke_linejoin="round",
                ),
                # Hoodie drawstring
                rx.el.line(x1="69", y1="93", x2="72", y2="110", class_name="doodle-stroke", stroke_width="1.4", stroke_linecap="round"),
                # Head group (gentle nod while coding)
                rx.el.g(
                    # Neck
                    rx.el.rect(x="56", y="74", width="14", height="14", rx="4", class_name="doodle-skin-fill doodle-stroke", stroke_width="1.6"),
                    # Back headphone band
                    rx.el.path(
                        d="M45 52 C44 26, 82 26, 82 52",
                        fill="none",
                        class_name="doodle-stroke",
                        stroke_width="3.6",
                        stroke_linecap="round",
                    ),
                    # Hair silhouette
                    rx.el.path(
                        d="M47 48 C46 33, 57 26, 70 28 C79 30, 84 37, 83 47 C79 41, 71 39, 63 40 C56 41, 51 44, 47 48 Z",
                        class_name="doodle-hair-fill doodle-stroke",
                        stroke_width="1.6",
                        stroke_linejoin="round",
                    ),
                    # Face oval
                    rx.el.path(
                        d="M49 48 C49 62, 54 78, 67 78 C79 78, 84 64, 83 48 C77 41, 55 41, 49 48 Z",
                        class_name="doodle-skin-fill doodle-stroke",
                        stroke_width="1.8",
                    ),
                    # Full neat beard & mustache
                    rx.el.path(
                        d="M50 59 C50 72, 57 80, 68 80 C79 80, 84 71, 83 59 C80 63, 76 65, 70 65 C62 65, 55 63, 50 59 Z",
                        class_name="doodle-hair-fill doodle-stroke",
                        stroke_width="1.5",
                        stroke_linejoin="round",
                    ),
                    # Friendly smile inside beard
                    rx.el.path(
                        d="M65 70 C68 72.5, 73 72.5, 76 70",
                        fill="none",
                        class_name="doodle-smile-stroke",
                        stroke_width="1.4",
                        stroke_linecap="round",
                    ),
                    # Glasses frames
                    rx.el.rect(x="56", y="51", width="12", height="9", rx="2.5", fill="none", class_name="doodle-stroke", stroke_width="1.7"),
                    rx.el.rect(x="71", y="51", width="12", height="9", rx="2.5", fill="none", class_name="doodle-stroke", stroke_width="1.7"),
                    rx.el.line(x1="68", y1="55", x2="71", y2="55", class_name="doodle-stroke", stroke_width="1.6"),
                    # Eyes behind glasses
                    rx.el.circle(cx="63", cy="55.5", r="1.5", class_name="doodle-ink-fill"),
                    rx.el.circle(cx="77", cy="55.5", r="1.5", class_name="doodle-ink-fill"),
                    # Over-ear headphone cup (foreground ear)
                    rx.el.rect(x="42", y="48", width="9", height="16", rx="4", class_name="doodle-metal doodle-stroke", stroke_width="1.7"),
                    class_name="doodle-coder-head",
                ),
                # Foreground typing arm + sleeve + hand
                rx.el.g(
                    rx.el.path(
                        d="M48 102 C46 118, 52 132, 68 134 L104 134 C108 134, 108 124, 102 124 L74 122 C66 121, 64 114, 64 102",
                        class_name="doodle-hoodie-fill doodle-stroke",
                        stroke_width="1.8",
                        stroke_linejoin="round",
                    ),
                    rx.el.ellipse(cx="108", cy="130", rx="7.5", ry="4.5", class_name="doodle-skin-fill doodle-stroke", stroke_width="1.6"),
                    class_name="doodle-coder-hand",
                ),
            ),
            # Laptop base + angled screen resting directly on the table surface (y = 144)
            rx.el.g(
                # Laptop screen glow cone
                rx.el.polygon(points="114,136 146,84 128,82 96,134", class_name="doodle-screen-glow"),
                # Laptop lid / display
                rx.el.path(
                    d="M142 138 L160 88 C161 85, 165 84, 167 86 L151 140 Z",
                    class_name="doodle-laptop-fill doodle-stroke",
                    stroke_width="1.9",
                    stroke_linejoin="round",
                ),
                # Laptop keyboard base
                rx.el.path(
                    d="M98 138 L151 138 L153 144 L96 144 Z",
                    class_name="doodle-laptop-fill doodle-stroke",
                    stroke_width="1.8",
                    stroke_linejoin="round",
                ),
            ),
            # Clean desk surface top edge — sits flush at the bottom of the Hero section
            # Everything below the table surface is intentionally omitted / clipped!
            rx.el.path(
                d="M14 144 L194 144 L194 152 L14 152 Z",
                class_name="doodle-desk-fill doodle-stroke",
                stroke_width="1.9",
                stroke_linejoin="round",
            ),
            view_box="0 16 206 136",
            width="196",
            height="130",
            display="block",
        ),
        class_name="hero-doodle-bl",
        aria_hidden="true",
    )


def hero_doodles() -> rx.Component:
    """Render the animated top-left and top-right editorial margin doodles."""
    return rx.fragment(
        _top_left_doodles(),
        _top_right_doodles(),
    )
