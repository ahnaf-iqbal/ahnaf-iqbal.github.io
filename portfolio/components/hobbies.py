"""Enclosed 08 · BEYOND WORK section housing Photography, Music, and Games/Anime/Cinephile subsections."""

import reflex as rx

from portfolio import styles
from portfolio.components.music import music_subsection
from portfolio.components.photography import photography_subsection
from portfolio.data import (
    CURRENTLY_LISTENING,
    CURRENTLY_PLAYING,
    CURRENTLY_WATCHING,
    HOBBIES_HEADER,
    HOBBY_TOP_THREES,
    MUSIC_SECTION,
    PHOTOGRAPHY_SECTION,
    STEAM_PROFILE,
)


def _jump_pill(num: str, label: str, href: str, expand_target: str | None = None) -> rx.Component:
    """Render a compact anchor pill linking to one of the three Beyond Work subsections."""
    extra_attrs = {"data-bw-jump": expand_target} if expand_target else {}
    return rx.link(
        rx.hstack(
            rx.text(
                num,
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
        custom_attrs=extra_attrs,
        _hover={
            "border_color": styles.ACCENT,
        },
    )


def _top_three_column(group: dict) -> rx.Component:
    """Render one Top 3 ranked list (TV Series, Games, or Anime) with mini poster thumbnails."""
    return rx.vstack(
        rx.hstack(
            rx.icon(group["icon"], size=13, color=styles.ACCENT),
            rx.text(
                group["label"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.ACCENT,
            ),
            align="center",
            spacing="2",
        ),
        rx.vstack(
            *[
                rx.hstack(
                    rx.box(
                        rx.image(
                            src=item["thumb"],
                            alt=item["title"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            class_name="photo-showcase-img",
                        ),
                        width="38px",
                        height="54px",
                        border_radius="7px",
                        overflow="hidden",
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                        background="#090E1A",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            f"0{idx + 1}",
                            font_family=styles.FONT_MONO,
                            font_size="10px",
                            font_weight="600",
                            letter_spacing="0.08em",
                            color=styles.TEXT_MUTED,
                        ),
                        rx.text(
                            item["title"],
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            font_weight="500",
                            line_height="1.35",
                            color=styles.TEXT_PRIMARY,
                        ),
                        spacing="0",
                        align="start",
                        min_width="0",
                        flex="1",
                    ),
                    align="center",
                    spacing="3",
                    width="100%",
                    padding_top="10px" if idx > 0 else "2px",
                    border_top=f"1px solid {styles.BORDER_SUBTLE}" if idx > 0 else "none",
                )
                for idx, item in enumerate(group["items"])
            ],
            spacing="2",
            align="start",
            width="100%",
            margin_top="4px",
        ),
        spacing="2",
        align="start",
        width="100%",
        padding="14px",
        border_radius="14px",
        background=styles.BG_SURFACE,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _steam_profile_bar() -> rx.Component:
    """Render the Steam Profile hyperlink card filling the bottom of the Top 3 card."""
    steam = STEAM_PROFILE
    return rx.link(
        rx.flex(
            rx.hstack(
                rx.box(
                    rx.image(
                        src=steam["avatar"],
                        alt=f"Steam avatar {steam['handle']}",
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        class_name="photo-showcase-img",
                    ),
                    width="46px",
                    height="46px",
                    border_radius="10px",
                    overflow="hidden",
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    background="#090E1A",
                    flex_shrink="0",
                ),
                rx.vstack(
                    rx.hstack(
                        rx.text(
                            steam["label"],
                            font_family=styles.FONT_MONO,
                            font_size="10.5px",
                            font_weight="600",
                            letter_spacing="0.14em",
                            color=styles.ACCENT,
                        ),
                        rx.text("·", color=styles.TEXT_MUTED),
                        rx.text(
                            steam["handle"],
                            font_family=styles.FONT_MONO,
                            font_size="11px",
                            font_weight="500",
                            color=styles.TEXT_PRIMARY,
                        ),
                        align="center",
                        spacing="2",
                    ),
                    rx.text(
                        steam["subtitle"],
                        font_family=styles.FONT_SANS,
                        font_size="13px",
                        color=styles.TEXT_SECONDARY,
                        line_height="1.45",
                    ),
                    spacing="1",
                    align="start",
                    min_width="0",
                ),
                align="center",
                spacing="3",
                flex="1",
                min_width="0",
            ),
            rx.hstack(
                rx.text(
                    "View Profile",
                    font_family=styles.FONT_MONO,
                    font_size="11px",
                    font_weight="600",
                    color=styles.ACCENT,
                ),
                rx.icon("arrow-up-right", size=14, color=styles.ACCENT),
                align="center",
                spacing="1",
                padding="6px 12px",
                border_radius=styles.RADIUS_PILL,
                background=rx.color_mode_cond(
                    light="rgba(82, 115, 106, 0.10)",
                    dark="rgba(139, 176, 166, 0.10)",
                ),
                border="1px solid",
                border_color=rx.color_mode_cond(
                    light="rgba(82, 115, 106, 0.28)",
                    dark="rgba(139, 176, 166, 0.25)",
                ),
                flex_shrink="0",
            ),
            justify="between",
            align="center",
            wrap="wrap",
            gap="12px",
            width="100%",
        ),
        href=steam["url"],
        is_external=True,
        underline="none",
        width="100%",
        display="block",
        padding="14px 16px",
        margin_top="18px",
        border_radius="14px",
        background=styles.BG_SURFACE,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        class_name="btn-press",
        _hover={
            "border_color": styles.ACCENT,
        },
    )


def _top_threes_card() -> rx.Component:
    """Render the left-column card housing Top 3 TV Series, Games & Anime + Steam Profile link."""
    return rx.flex(
        rx.box(
            rx.text(
                "ALL-TIME TOP 3 · TV SERIES, GAMES & ANIME",
                font_family=styles.FONT_SANS,
                font_size="11.5px",
                font_weight="600",
                letter_spacing="0.2em",
                color=styles.ACCENT,
            ),
            rx.text(
                "Comfort sitcoms, sprawling open worlds, and high-stakes anime that have stuck with me over the years.",
                class_name="body-pretty",
                font_family=styles.FONT_SANS,
                font_size="14.5px",
                line_height="1.7",
                color=styles.TEXT_SECONDARY,
                margin_top="10px",
            ),
            rx.grid(
                *[_top_three_column(group) for group in HOBBY_TOP_THREES],
                columns=rx.breakpoints(initial="1", sm="3"),
                gap="12px",
                width="100%",
                margin_top="18px",
            ),
            width="100%",
        ),
        _steam_profile_bar(),
        direction="column",
        justify="between",
        width="100%",
        height="100%",
        padding=rx.breakpoints(initial="22px", md="28px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _currently_into_card() -> rx.Component:
    """Render the right-column companion 'NOW · CURRENTLY INTO' card with mini thumbnails."""
    watching = CURRENTLY_WATCHING
    listening = CURRENTLY_LISTENING
    playing = CURRENTLY_PLAYING

    def _media_block(item: dict[str, str], top_divider: bool = False) -> rx.Component:
        return rx.vstack(
            rx.text(
                item["category"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.12em",
                color=styles.TEXT_MUTED,
            ),
            rx.hstack(
                rx.box(
                    rx.image(
                        src=item["thumb"],
                        alt=item["title"],
                        width="100%",
                        height="100%",
                        object_fit="cover",
                        display="block",
                        class_name="photo-showcase-img",
                    ),
                    width="48px",
                    height="68px",
                    border_radius="8px",
                    overflow="hidden",
                    border="1px solid",
                    border_color=styles.BORDER_SUBTLE,
                    background="#090E1A",
                    flex_shrink="0",
                ),
                rx.vstack(
                    rx.text(
                        item["title"],
                        font_family=styles.FONT_DISPLAY_SERIF,
                        font_size="20px",
                        font_weight="500",
                        line_height="1.2",
                        color=styles.TEXT_PRIMARY,
                    ),
                    rx.text(
                        item["note"],
                        class_name="body-pretty",
                        font_family=styles.FONT_SANS,
                        font_size="13px",
                        line_height="1.55",
                        color=styles.TEXT_SECONDARY,
                    ),
                    spacing="1",
                    align="start",
                    min_width="0",
                    flex="1",
                ),
                align="center",
                spacing="3",
                width="100%",
                padding="10px 12px",
                border_radius="14px",
                background=styles.BG_SURFACE,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            spacing="2",
            align="start",
            width="100%",
            padding_top="16px" if top_divider else "0px",
            border_top=f"1px solid {styles.BORDER_SUBTLE}" if top_divider else "none",
        )

    watching_block = _media_block(watching, top_divider=False)

    val = playing["valorant"]
    playing_block = rx.vstack(
        rx.flex(
            rx.text(
                playing["category"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.12em",
                color=styles.TEXT_MUTED,
            ),
            rx.hstack(
                rx.el.button(
                    class_name="pg-dot is-active",
                    custom_attrs={
                        "data-play-dot": "0",
                        "type": "button",
                        "aria-label": "Show currently playing overview",
                    },
                ),
                rx.el.button(
                    class_name="pg-dot",
                    custom_attrs={
                        "data-play-dot": "1",
                        "type": "button",
                        "aria-label": "Show Valorant peak rank and main agent",
                    },
                ),
                align="center",
                spacing="1",
            ),
            justify="between",
            align="center",
            width="100%",
        ),
        rx.box(
            rx.flex(
                # Slide 1: Overview
                rx.hstack(
                    rx.box(
                        rx.image(
                            src=playing["thumb"],
                            alt=playing["title"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            class_name="photo-showcase-img",
                        ),
                        width="48px",
                        height="68px",
                        border_radius="8px",
                        overflow="hidden",
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                        background="#090E1A",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            playing["title"],
                            font_family=styles.FONT_DISPLAY_SERIF,
                            font_size="20px",
                            font_weight="500",
                            line_height="1.2",
                            color=styles.TEXT_PRIMARY,
                        ),
                        rx.text(
                            playing["note"],
                            class_name="body-pretty",
                            font_family=styles.FONT_SANS,
                            font_size="13px",
                            line_height="1.55",
                            color=styles.TEXT_SECONDARY,
                        ),
                        spacing="1",
                        align="start",
                        min_width="0",
                        flex="1",
                    ),
                    align="center",
                    spacing="3",
                    width="50%",
                    flex_shrink="0",
                    padding="10px 12px",
                ),
                # Slide 2: Valorant Peak Rank & Most Played Agent
                rx.hstack(
                    rx.box(
                        rx.image(
                            src=val["agent_thumb"],
                            alt=f"Valorant Agent {val['most_played_agent']}",
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            class_name="photo-showcase-img",
                        ),
                        width="48px",
                        height="68px",
                        border_radius="8px",
                        overflow="hidden",
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                        background="#0F1923",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.hstack(
                            rx.image(
                                src=val["rank_icon"],
                                alt=val["peak_rank"],
                                width="20px",
                                height="20px",
                                object_fit="contain",
                                flex_shrink="0",
                            ),
                            rx.text(
                                val["title"],
                                font_family=styles.FONT_DISPLAY_SERIF,
                                font_size="20px",
                                font_weight="500",
                                line_height="1.2",
                                color=styles.TEXT_PRIMARY,
                            ),
                            align="center",
                            spacing="2",
                        ),
                        rx.flex(
                            rx.text(
                                f"Peak Rank: {val['peak_rank']}",
                                font_family=styles.FONT_MONO,
                                font_size="11.5px",
                                font_weight="600",
                                color=styles.ACCENT,
                            ),
                            rx.text(
                                "|",
                                font_family=styles.FONT_MONO,
                                font_size="11.5px",
                                color=styles.TEXT_MUTED,
                            ),
                            rx.text(
                                f"Most Played Agent: {val['most_played_agent']}",
                                font_family=styles.FONT_MONO,
                                font_size="11.5px",
                                font_weight="500",
                                color=styles.TEXT_PRIMARY,
                            ),
                            wrap="wrap",
                            align="center",
                            gap="6px",
                        ),
                        spacing="2",
                        align="start",
                        min_width="0",
                        flex="1",
                    ),
                    align="center",
                    spacing="3",
                    width="50%",
                    flex_shrink="0",
                    padding="10px 12px",
                ),
                width="200%",
                align="stretch",
                style={
                    "transition": "transform 520ms cubic-bezier(0.22, 1, 0.36, 1)",
                    "transform": "translateX(0%)",
                },
                custom_attrs={"data-play-track": "1"},
            ),
            width="100%",
            overflow="hidden",
            border_radius="14px",
            background=styles.BG_SURFACE,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        spacing="2",
        align="start",
        width="100%",
        padding_top="16px",
        border_top=f"1px solid {styles.BORDER_SUBTLE}",
        custom_attrs={"data-play-slider": "1"},
    )

    listening_block = rx.vstack(
        rx.text(
            listening["category"],
            font_family=styles.FONT_MONO,
            font_size="10.5px",
            font_weight="600",
            letter_spacing="0.12em",
            color=styles.TEXT_MUTED,
        ),
        rx.vstack(
            *[
                rx.hstack(
                    rx.box(
                        rx.image(
                            src=artist["thumb"],
                            alt=artist["name"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            class_name="photo-showcase-img",
                        ),
                        width="38px",
                        height="38px",
                        border_radius="8px",
                        overflow="hidden",
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                        background="#090E1A",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            artist["name"],
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            line_height="1.25",
                            color=styles.TEXT_PRIMARY,
                        ),
                        rx.text(
                            artist["genre"],
                            font_family=styles.FONT_MONO,
                            font_size="10.5px",
                            color=styles.TEXT_MUTED,
                            line_height="1.25",
                        ),
                        spacing="0",
                        align="start",
                        min_width="0",
                        flex="1",
                    ),
                    align="center",
                    spacing="3",
                    width="100%",
                    padding_top="8px" if idx > 0 else "0px",
                    border_top=f"1px solid {styles.BORDER_SUBTLE}" if idx > 0 else "none",
                )
                for idx, artist in enumerate(listening["artists"])
            ],
            spacing="2",
            align="start",
            width="100%",
            padding="12px",
            border_radius="14px",
            background=styles.BG_SURFACE,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        spacing="2",
        align="start",
        width="100%",
        padding_top="16px",
        border_top=f"1px solid {styles.BORDER_SUBTLE}",
    )

    return rx.box(
        rx.hstack(
            rx.box(
                width="7px",
                height="7px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=f"0 0 8px {styles.ACCENT}",
                flex_shrink="0",
            ),
            rx.text(
                "NOW · CURRENTLY INTO",
                font_family=styles.FONT_SANS,
                font_size="11.5px",
                font_weight="600",
                letter_spacing="0.2em",
                color=styles.ACCENT,
            ),
            align="center",
            spacing="2",
        ),
        rx.vstack(
            watching_block,
            listening_block,
            playing_block,
            spacing="4",
            align="start",
            width="100%",
            margin_top="18px",
        ),
        width="100%",
        height="100%",
        padding=rx.breakpoints(initial="22px", md="28px"),
        border_radius="20px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _entertainment_subsection() -> rx.Component:
    """Render the third subsection inside 08 · BEYOND WORK: Games, Anime & Cinephile."""
    return rx.vstack(
        rx.vstack(
            rx.text(
                HOBBIES_HEADER["entertainment_kicker"],
                font_family=styles.FONT_MONO,
                font_size="11px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                HOBBIES_HEADER["entertainment_title"],
                as_="h3",
                class_name="heading-balance",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size=rx.breakpoints(initial="24px", sm="28px", md="32px"),
                font_weight="500",
                line_height="1.18",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
                max_width="720px",
            ),
            spacing="2",
            align="start",
            width="100%",
        ),
        rx.grid(
            _top_threes_card(),
            _currently_into_card(),
            columns=rx.breakpoints(initial="1", lg="2"),
            gap="24px",
            width="100%",
            align_items="stretch",
            class_name="skills-split-grid",
        ),
        id="entertainment",
        scroll_margin_top="96px",
        spacing="5",
        align="start",
        width="100%",
        padding_top="32px",
        border_top="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )


def _mobile_bw_photo_strip(items: list[dict], heading_label: str) -> rx.Component:
    """Compact swipeable 16:10 photo carousel with overlaid counter & tap-to-enlarge."""
    total = len(items)
    first_short = items[0]["title"].split("—")[0].strip()
    return rx.vstack(
        rx.text(
            heading_label,
            font_family=styles.FONT_MONO,
            font_size="10px",
            font_weight="600",
            letter_spacing="0.14em",
            color=styles.ACCENT,
        ),
        rx.box(
            rx.box(
                *[
                    rx.box(
                        rx.image(
                            src=it["src"],
                            alt=it["title"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            loading="eager" if idx < 2 else "lazy",
                            custom_attrs={
                                "data-cert-trigger": "1",
                                "data-cert-src": it["src"],
                                "data-cert-title": it["title"],
                                "data-cert-issuer": it["caption"],
                            },
                        ),
                        class_name="mob-photo-slide",
                        custom_attrs={
                            "data-slide-short": it["title"].split("—")[0].strip(),
                        },
                    )
                    for idx, it in enumerate(items)
                ],
                class_name="mob-photo-track",
                custom_attrs={"data-mob-photo-track": "1"},
            ),
            rx.box(
                rx.text(
                    f"1 / {total} · {first_short}",
                    font_family=styles.FONT_MONO,
                    font_size="10px",
                    font_weight="600",
                    color="#F8FAFC",
                    white_space="nowrap",
                    overflow="hidden",
                    text_overflow="ellipsis",
                    max_width="250px",
                    custom_attrs={"data-mob-photo-label": "1"},
                ),
                class_name="mob-photo-counter-pill",
            ),
            position="relative",
            width="100%",
            aspect_ratio="16 / 10",
            border_radius="14px",
            overflow="hidden",
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
            background="#090E1A",
        ),
        spacing="2",
        align="start",
        width="100%",
    )


def _mobile_bw_story_accordion(title: str, years: str, story: str, tags: list[str]) -> rx.Component:
    paragraphs = [p.strip() for p in story.split("\n\n") if p.strip()]
    return rx.box(
        rx.el.button(
            rx.flex(
                rx.text(
                    title,
                    font_family=styles.FONT_SANS,
                    font_size="13px",
                    font_weight="600",
                    color=styles.TEXT_PRIMARY,
                ),
                rx.text(
                    f"· {years}",
                    font_family=styles.FONT_MONO,
                    font_size="10.5px",
                    color=styles.TEXT_MUTED,
                ),
                align="center",
                gap="6px",
            ),
            rx.box(
                rx.icon("chevron-down", size=15),
                class_name="mob-acc-chevron",
                color=styles.TEXT_MUTED,
            ),
            type="button",
            class_name="mob-acc-trigger",
            custom_attrs={"data-mob-acc-btn": "1", "aria-expanded": "false"},
        ),
        rx.vstack(
            *[
                rx.text(
                    para,
                    class_name="body-pretty",
                    font_family=styles.FONT_SANS,
                    font_size="13px",
                    line_height="1.62",
                    color=styles.TEXT_SECONDARY,
                )
                for para in paragraphs
            ],
            rx.flex(
                *[
                    rx.box(
                        rx.text(
                            t,
                            font_family=styles.FONT_MONO,
                            font_size="9.5px",
                            color=styles.TEXT_SECONDARY,
                        ),
                        padding="3px 8px",
                        border_radius=styles.RADIUS_PILL,
                        background=styles.BG_SURFACE,
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                    )
                    for t in tags
                ],
                wrap="wrap",
                gap="6px",
                padding_top="4px",
            ),
            spacing="3",
            align="start",
            width="100%",
            class_name="mob-acc-body is-collapsed",
            custom_attrs={"data-mob-acc-body": "1"},
        ),
        width="100%",
        padding_x="12px",
        border_radius="14px",
        background=styles.BG_SURFACE_INNER,
        border="1px solid",
        border_color=styles.BORDER_SUBTLE,
        class_name="mob-acc-wrap",
    )


def _mobile_beyond_work_view() -> rx.Component:
    """Compact mobile Beyond Work (<768px): 3 tabs (Photography | Music | Watch & Play) + swipe posters."""
    pg = PHOTOGRAPHY_SECTION
    ms = MUSIC_SECTION

    wp_map = [
        ("tv", "SERIES", HOBBY_TOP_THREES[0]["items"]),
        ("games", "GAME", HOBBY_TOP_THREES[1]["items"]),
        ("anime", "ANIME", HOBBY_TOP_THREES[2]["items"]),
    ]
    wp_cards: list[rx.Component] = []
    for cat_key, badge_text, items in wp_map:
        for it in items:
            wp_cards.append(
                rx.vstack(
                    rx.box(
                        rx.image(
                            src=it["thumb"],
                            alt=it["title"],
                            width="100%",
                            height="100%",
                            object_fit="cover",
                            display="block",
                            loading="lazy",
                        ),
                        rx.box(
                            rx.text(
                                badge_text,
                                font_family=styles.FONT_MONO,
                                font_size="9px",
                                font_weight="600",
                                letter_spacing="0.1em",
                                color="#F8FAFC",
                            ),
                            class_name="mob-proj-media-badge",
                        ),
                        position="relative",
                        width="100%",
                        aspect_ratio="3 / 4",
                        overflow="hidden",
                        background="#090E1A",
                    ),
                    rx.box(
                        rx.text(
                            it["title"],
                            font_family=styles.FONT_SANS,
                            font_size="12.5px",
                            font_weight="600",
                            line_height="1.28",
                            color=styles.TEXT_PRIMARY,
                            text_align="center",
                            class_name="mob-proj-hook",
                        ),
                        padding="10px 8px",
                        width="100%",
                    ),
                    spacing="0",
                    align="center",
                    class_name="mob-wp-card",
                    custom_attrs={"data-mob-wp-card": cat_key},
                )
            )

    photo_pane = rx.vstack(
        _mobile_bw_photo_strip(pg["shots"], "SELECTED FRAMES · SWIPE OR TAP"),
        _mobile_bw_photo_strip(pg["memories"], "SPECIAL MEMORIES · AWARDS"),
        _mobile_bw_story_accordion(pg["card_kicker"].title(), pg["card_years"], pg["story"], pg["tags"]),
        spacing="4",
        align="start",
        width="100%",
        class_name="mob-tab-pane is-active",
        custom_attrs={"data-mob-tab-pane": "0"},
    )

    music_pane = rx.vstack(
        _mobile_bw_photo_strip(ms["frames"], "DYSTOPIA · SPRING 2016 STAGE FRAMES"),
        rx.vstack(
            rx.text(
                CURRENTLY_LISTENING["category"],
                font_family=styles.FONT_MONO,
                font_size="10px",
                font_weight="600",
                letter_spacing="0.14em",
                color=styles.ACCENT,
            ),
            rx.flex(
                *[
                    rx.flex(
                        rx.image(
                            src=art["thumb"],
                            alt=art["name"],
                            width="26px",
                            height="26px",
                            border_radius=styles.RADIUS_PILL,
                            object_fit="cover",
                            flex_shrink="0",
                        ),
                        rx.vstack(
                            rx.text(
                                art["name"],
                                font_family=styles.FONT_SANS,
                                font_size="11.5px",
                                font_weight="600",
                                color=styles.TEXT_PRIMARY,
                                white_space="nowrap",
                            ),
                            rx.text(
                                art["genre"],
                                font_family=styles.FONT_MONO,
                                font_size="9.5px",
                                color=styles.TEXT_MUTED,
                                white_space="nowrap",
                            ),
                            spacing="0",
                            align="start",
                        ),
                        align="center",
                        gap="8px",
                        padding="6px 10px 6px 6px",
                        border_radius=styles.RADIUS_PILL,
                        background=styles.BG_SURFACE,
                        border="1px solid",
                        border_color=styles.BORDER_SUBTLE,
                    )
                    for art in CURRENTLY_LISTENING["artists"]
                ],
                wrap="wrap",
                gap="7px",
                width="100%",
            ),
            spacing="2",
            align="start",
            width="100%",
            padding="12px",
            border_radius="14px",
            background=styles.BG_SURFACE_INNER,
            border="1px solid",
            border_color=styles.BORDER_SUBTLE,
        ),
        _mobile_bw_story_accordion(ms["card_kicker"].title(), ms["card_years"], ms["story"], ms["tags"]),
        spacing="4",
        align="start",
        width="100%",
        class_name="mob-tab-pane",
        custom_attrs={"data-mob-tab-pane": "1"},
    )

    watch_play_pane = rx.vstack(
        rx.flex(
            *[
                rx.el.button(
                    lbl,
                    type="button",
                    class_name="mob-filter-chip is-active" if idx == 0 else "mob-filter-chip",
                    custom_attrs={"data-mob-wp-filter": key},
                )
                for idx, (key, lbl) in enumerate(
                    [("all", "All"), ("tv", "TV Series"), ("games", "Games"), ("anime", "Anime")]
                )
            ],
            class_name="mob-filter-bar",
            width="100%",
        ),
        rx.box(
            *wp_cards,
            class_name="mob-wp-track",
            custom_attrs={"data-mob-wp-track": "1"},
        ),
        rx.vstack(
            rx.flex(
                rx.image(
                    src=CURRENTLY_WATCHING["thumb"],
                    alt=CURRENTLY_WATCHING["title"],
                    width="42px",
                    height="42px",
                    border_radius="10px",
                    object_fit="cover",
                    flex_shrink="0",
                ),
                rx.vstack(
                    rx.text(
                        "CURRENTLY WATCHING",
                        font_family=styles.FONT_MONO,
                        font_size="9.5px",
                        font_weight="600",
                        letter_spacing="0.12em",
                        color=styles.ACCENT,
                    ),
                    rx.text(
                        CURRENTLY_WATCHING["title"],
                        font_family=styles.FONT_SANS,
                        font_size="13.5px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                    ),
                    rx.text(
                        CURRENTLY_WATCHING["note"],
                        font_family=styles.FONT_SANS,
                        font_size="11.5px",
                        color=styles.TEXT_SECONDARY,
                        class_name="mob-proj-hook",
                    ),
                    spacing="0",
                    align="start",
                    flex="1",
                    min_width="0",
                ),
                align="center",
                gap="10px",
                width="100%",
                padding="10px 12px",
                border_radius="14px",
                background=styles.BG_SURFACE_INNER,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            rx.flex(
                rx.image(
                    src=CURRENTLY_PLAYING["valorant"]["rank_icon"],
                    alt=CURRENTLY_PLAYING["valorant"]["peak_rank"],
                    width="38px",
                    height="38px",
                    object_fit="contain",
                    flex_shrink="0",
                ),
                rx.vstack(
                    rx.text(
                        f"CURRENTLY PLAYING · {CURRENTLY_PLAYING['valorant']['peak_rank'].upper()} · {CURRENTLY_PLAYING['valorant']['most_played_agent'].upper()}",
                        font_family=styles.FONT_MONO,
                        font_size="9.5px",
                        font_weight="600",
                        letter_spacing="0.1em",
                        color=styles.ACCENT,
                    ),
                    rx.text(
                        CURRENTLY_PLAYING["title"],
                        font_family=styles.FONT_SANS,
                        font_size="13.5px",
                        font_weight="600",
                        color=styles.TEXT_PRIMARY,
                    ),
                    spacing="0",
                    align="start",
                    flex="1",
                    min_width="0",
                ),
                rx.link(
                    rx.flex(
                        rx.text("Steam", font_size="11.5px", font_weight="600"),
                        rx.icon("arrow-up-right", size=12),
                        align="center",
                        gap="3px",
                    ),
                    href=STEAM_PROFILE["url"],
                    is_external=True,
                    underline="none",
                    class_name="mob-proj-sec-btn btn-press",
                    style={"height": "30px", "padding": "0 10px"},
                ),
                align="center",
                gap="10px",
                width="100%",
                padding="10px 12px",
                border_radius="14px",
                background=styles.BG_SURFACE_INNER,
                border="1px solid",
                border_color=styles.BORDER_SUBTLE,
            ),
            spacing="2",
            width="100%",
        ),
        spacing="3",
        align="start",
        width="100%",
        class_name="mob-tab-pane",
        custom_attrs={"data-mob-tab-pane": "2", "data-mob-wp-wrap": "1"},
    )

    return rx.vstack(
        rx.vstack(
            rx.text(
                HOBBIES_HEADER["kicker"],
                font_family=styles.FONT_MONO,
                font_size="10.5px",
                font_weight="600",
                letter_spacing="0.16em",
                color=styles.ACCENT,
            ),
            rx.heading(
                HOBBIES_HEADER["title"],
                as_="h2",
                class_name="heading-balance",
                font_family=styles.FONT_DISPLAY_SERIF,
                font_size="27px",
                font_weight="500",
                line_height="1.15",
                letter_spacing="-0.02em",
                color=styles.TEXT_PRIMARY,
            ),
            rx.text(
                HOBBIES_HEADER["subtitle"],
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
        rx.flex(
            *[
                rx.el.button(
                    lbl,
                    type="button",
                    class_name="mob-seg-btn is-active" if idx == 0 else "mob-seg-btn",
                    custom_attrs={"data-mob-tab-btn": str(idx)},
                )
                for idx, lbl in enumerate(["Photography", "Music", "Watch & Play"])
            ],
            class_name="mob-seg-track",
            width="100%",
        ),
        rx.el.div(
            rx.el.span("←", aria_hidden="true"),
            rx.el.span("TAP TO SWITCH"),
            rx.el.span("→", aria_hidden="true"),
            class_name="mob-switch-hint",
        ),
        rx.box(
            photo_pane,
            music_pane,
            watch_play_pane,
            width="100%",
        ),
        spacing="4",
        align="start",
        width="100%",
        display=rx.breakpoints(initial="flex", md="none"),
        custom_attrs={"data-mob-tab-group": "beyond-work"},
    )


def hobbies_section() -> rx.Component:
    """Render the unified enclosed 08 · BEYOND WORK section containing 3 subsections."""
    header = rx.vstack(
        rx.vstack(
            rx.box(
                width="8px",
                height="8px",
                border_radius=styles.RADIUS_PILL,
                background=styles.ACCENT,
                box_shadow=rx.color_mode_cond(
                    light="0 0 0 7px rgba(82, 115, 106, 0.14)",
                    dark="0 0 0 8px rgba(139, 176, 166, 0.14)",
                ),
                margin_left="6px",
                margin_bottom="6px",
            ),
            rx.text(
                HOBBIES_HEADER["kicker"],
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
            HOBBIES_HEADER["title"],
            as_="h2",
            class_name="heading-balance",
            font_family=styles.FONT_DISPLAY_SERIF,
            font_size=rx.breakpoints(initial="30px", sm="36px", md="42px"),
            font_weight="500",
            line_height="1.15",
            letter_spacing="-0.02em",
            color=styles.TEXT_PRIMARY,
            max_width="760px",
        ),
        rx.text(
            HOBBIES_HEADER["subtitle"],
            class_name="body-pretty",
            font_family=styles.FONT_SANS,
            font_size="15px",
            line_height="1.65",
            color=styles.TEXT_SECONDARY,
            max_width="680px",
        ),
        rx.flex(
            _jump_pill("01", "Photography", "#photography"),
            _jump_pill("02", "Music", "#music", expand_target="music"),
            _jump_pill("03", "TV Series, Games & Anime", "#entertainment", expand_target="entertainment"),
            wrap="wrap",
            gap="8px",
            padding_top="4px",
        ),
        spacing="3",
        align="start",
        width="100%",
        padding_bottom="8px",
        border_bottom="1px solid",
        border_color=styles.BORDER_SUBTLE,
    )

    return rx.el.section(
        rx.box(
            _mobile_beyond_work_view(),
            rx.vstack(
                header,
                photography_subsection(),
                rx.vstack(
                    music_subsection(),
                    _entertainment_subsection(),
                    spacing="8",
                    align="start",
                    width="100%",
                    class_name="bw-extra-group is-collapsed",
                    custom_attrs={"data-bw-extra": "1"},
                ),
                rx.vstack(
                    rx.el.button(
                        rx.text(
                            "See more (Music, TV Series, Games & Anime)",
                            font_family=styles.FONT_SANS,
                            font_size="13.5px",
                            font_weight="600",
                            custom_attrs={"data-bw-toggle-label": "1"},
                        ),
                        rx.box(
                            rx.icon("arrow-down", size=14),
                            class_name="ec-icon-down",
                            display="inline-flex",
                            align_items="center",
                            color=styles.ACCENT,
                        ),
                        rx.box(
                            rx.icon("arrow-up", size=14),
                            class_name="ec-icon-up",
                            display="inline-flex",
                            align_items="center",
                            color=styles.ACCENT,
                        ),
                        class_name="ec-toggle-btn",
                        custom_attrs={
                            "data-bw-toggle": "1",
                            "type": "button",
                            "aria-expanded": "false",
                        },
                        display="inline-flex",
                        align_items="center",
                        gap="8px",
                        padding="9px 18px",
                        border_radius=styles.RADIUS_PILL,
                        cursor="pointer",
                    ),
                    rx.text(
                        "Includes 02 / Music & 03 / TV Series, Games & Anime",
                        font_family=styles.FONT_MONO,
                        font_size="11px",
                        color=styles.TEXT_MUTED,
                        text_align="center",
                        custom_attrs={"data-bw-toggle-hint": "1"},
                    ),
                    align="center",
                    spacing="2",
                    width="100%",
                    padding_top="4px",
                ),
                spacing="8",
                align="start",
                width="100%",
                display=rx.breakpoints(initial="none", md="flex"),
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
        id="hobbies",
        scroll_margin_top="88px",
        width="100%",
        padding_x=rx.breakpoints(initial="14px", md="24px"),
        custom_attrs={"data-bw-section": "1"},
    )
