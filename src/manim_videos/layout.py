from manim import DOWN, UP, VGroup

from manim_videos.constants import MARGIN_BOTTOM, MARGIN_TOP, MARGIN_X


def title_zone(mob) -> None:
    """Place mob in upper safe zone (below TikTok UI overlay)."""
    mob.to_edge(UP, buff=MARGIN_TOP)


def caption_zone(mob) -> None:
    """Place mob in lower safe zone (above caption / controls)."""
    mob.to_edge(DOWN, buff=MARGIN_BOTTOM)


def center_safe(mob) -> None:
    """Keep mob horizontally within side safe margins."""
    mob.move_to(mob.get_center())
    max_width = 9 - 2 * MARGIN_X
    if mob.width > max_width:
        mob.scale_to_fit_width(max_width)


def stack_vertical(*mobs, buff: float = 0.5) -> VGroup:
    """Stack mobjects vertically, centered."""
    group = VGroup(*mobs).arrange(DOWN, buff=buff)
    group.move_to([0, 0, 0])
    return group
