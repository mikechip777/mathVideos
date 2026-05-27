"""Rounded boxes, notebook backgrounds, and typography helpers."""

from manim import DOWN, LEFT, Axes, Line, MathTex, Rectangle, SurroundingRectangle, Text, VGroup, config

from manim_videos.constants import (
    AXIS_COLOR,
    AXIS_LABEL_FONT_SIZE,
    AXES_STROKE,
    AXES_HEIGHT,
    AXES_WIDTH,
    BOX_BUFF,
    BOX_CORNER_RADIUS,
    CONTENT_Y,
    EQUATION_BOX_COLOR,
    EQUATION_BOX_STROKE,
    EQUATION_COLOR,
    EQUATION_FONT_SIZE,
    EQUATION_Y,
    PAPER_BG_COLOR,
    PAPER_BOTTOM_PADDING,
    PAPER_DESK_COLOR,
    PAPER_FONT_NAME,
    PAPER_LINE_SPACING,
    PAPER_LINE_COLOR,
    PAPER_MARGIN_COLOR,
    PAPER_MARGIN_X,
    PAPER_SHADOW_COLOR,
    PAPER_SHEET_HEIGHT_PAD,
    PAPER_SHEET_WIDTH_PAD,
    PAPER_TEXT_COLOR,
    PAPER_TOP_OFFSET,
    PLOT_COLOR,
    TITLE_BOX_COLOR,
    TITLE_BOX_STROKE,
    TITLE_COLOR,
    TITLE_FONT_SIZE,
    TITLE_Y,
)


def paper_text(
    text: str,
    *,
    font_size: float,
    color: str = PAPER_TEXT_COLOR,
    font: str = PAPER_FONT_NAME,
    **kwargs,
) -> Text:
    """Text styled like handwriting on a notebook page."""
    return Text(
        text,
        font_size=font_size,
        color=color,
        font=font,
        **kwargs,
    )


def paper_line_y(index: int) -> float:
    """Return the y coordinate of the given notebook line index."""
    sheet_height = config.frame_height - PAPER_SHEET_HEIGHT_PAD
    return sheet_height / 2 - PAPER_TOP_OFFSET - index * PAPER_LINE_SPACING


def paper_gap_y(index: int, *, ratio: float = 0.5) -> float:
    """Return the y coordinate centered between two notebook lines."""
    return paper_line_y(index) - PAPER_LINE_SPACING * ratio


def paper_text_y(index: int, *, offset_above_lower_line: float = 0.12) -> float:
    """Return a text position slightly above the lower line of a notebook gap."""
    return paper_line_y(index + 1) + offset_above_lower_line


def rounded_label_box(
    content,
    border_color,
    *,
    stroke_width: float = 2.5,
    fill_opacity: float = 0.0,
) -> VGroup:
    """Wrap content in a rounded rectangle like the reference video."""
    box = SurroundingRectangle(
        content,
        color=border_color,
        buff=BOX_BUFF,
        corner_radius=BOX_CORNER_RADIUS,
        stroke_width=stroke_width,
    )
    box.set_fill(color=border_color, opacity=fill_opacity)
    return VGroup(box, content)


def school_paper_background(
    *,
    line_spacing: float = PAPER_LINE_SPACING,
    horizontal_padding: float = 0.35,
) -> VGroup:
    """Elementary notebook-paper background for beginner math videos."""
    return school_paper_sheet(
        line_spacing=line_spacing,
        horizontal_padding=horizontal_padding,
    )


def school_paper_sheet(
    *,
    line_spacing: float = PAPER_LINE_SPACING,
    horizontal_padding: float = 0.35,
    background_color: str = PAPER_BG_COLOR,
    page_stroke_color: str = "#E6DBC5",
    line_color: str = PAPER_LINE_COLOR,
    margin_color: str = PAPER_MARGIN_COLOR,
    shadow_color: str = PAPER_SHADOW_COLOR,
    line_opacity: float = 0.6,
    margin_opacity: float = 0.75,
) -> VGroup:
    """Single notebook sheet with subtle shadow for page-turn transitions."""
    shadow = Rectangle(
        width=config.frame_width - PAPER_SHEET_WIDTH_PAD,
        height=config.frame_height - PAPER_SHEET_HEIGHT_PAD,
        stroke_width=0,
        fill_color=shadow_color,
        fill_opacity=0.25,
    )
    shadow.shift([0.1, -0.1, 0])

    page = Rectangle(
        width=config.frame_width - PAPER_SHEET_WIDTH_PAD,
        height=config.frame_height - PAPER_SHEET_HEIGHT_PAD,
        stroke_width=1.2,
        stroke_color=page_stroke_color,
        fill_color=background_color,
        fill_opacity=1.0,
    )

    x_left = page.get_left()[0] + horizontal_padding
    x_right = page.get_right()[0] - horizontal_padding
    y_top = page.get_top()[1] - PAPER_TOP_OFFSET
    y_bottom = page.get_bottom()[1] + PAPER_BOTTOM_PADDING

    lines = VGroup()
    y = y_top
    while y >= y_bottom:
        lines.add(
            Line(
                [x_left, y, 0],
                [x_right, y, 0],
                color=line_color,
                stroke_width=1.2,
                stroke_opacity=line_opacity,
            )
        )
        y -= line_spacing

    margin_x = page.get_left()[0] + PAPER_MARGIN_X
    margin = Line(
        [margin_x, page.get_top()[1] - 0.3, 0],
        [margin_x, page.get_bottom()[1] + 0.3, 0],
        color=margin_color,
        stroke_width=2.0,
        stroke_opacity=margin_opacity,
    )

    return VGroup(shadow, page, lines, margin)


def title_block(title: str) -> VGroup:
    """Top title with pink rounded border."""
    text = paper_text(
        title,
        font_size=TITLE_FONT_SIZE,
        color=TITLE_COLOR,
    )
    block = rounded_label_box(
        text,
        TITLE_BOX_COLOR,
        stroke_width=TITLE_BOX_STROKE,
    )
    block.move_to([0, TITLE_Y, 0])
    return block


def equation_block(
    latex: str,
    *,
    font_size: float | None = None,
    anchor: VGroup | None = None,
    buff: float = 0.35,
) -> VGroup:
    """Equation with cyan rounded border; place below *anchor* when given."""
    tex = MathTex(
        latex,
        font_size=font_size or EQUATION_FONT_SIZE,
        color=EQUATION_COLOR,
    )
    block = rounded_label_box(
        tex,
        EQUATION_BOX_COLOR,
        stroke_width=EQUATION_BOX_STROKE,
    )
    if anchor is not None:
        block.next_to(anchor, DOWN, buff=buff)
    else:
        block.move_to([0, EQUATION_Y, 0])
    return block


def standard_axes(
    x_range: tuple[float, float] = (-1.8, 1.8),
    y_range: tuple[float, float] = (-1.4, 1.8),
    *,
    x_length: float = AXES_WIDTH,
    y_length: float = AXES_HEIGHT,
    content_y: float = CONTENT_Y,
) -> tuple[Axes, VGroup]:
    """White minimalist axes like the sample (no grid). Returns (axes, full group)."""
    axes = Axes(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        axis_config={
            "color": AXIS_COLOR,
            "stroke_width": AXES_STROKE,
            "include_tip": False,
            "include_ticks": False,
        },
    )
    x_label = MathTex("x", font_size=AXIS_LABEL_FONT_SIZE, color=AXIS_COLOR)
    y_label = MathTex("y", font_size=AXIS_LABEL_FONT_SIZE, color=AXIS_COLOR)
    x_label.next_to(axes.x_axis.get_end(), DOWN, buff=0.12)
    y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.12)
    group = VGroup(axes, x_label, y_label)
    group.move_to([0, content_y, 0])
    return axes, group


def equal_aspect_lengths(
    x_range: tuple[float, float],
    y_range: tuple[float, float],
    *,
    width: float = AXES_WIDTH,
    y_scale: float = 1.0,
) -> tuple[float, float]:
    """
    Return (x_length, y_length) with matched axis unit scales.

    y_scale < 1 shortens the plot vertically (useful on 9:16 frames so the
    heart is not tall/narrow).
    """
    x_span = x_range[1] - x_range[0]
    y_span = y_range[1] - y_range[0]
    return width, width * y_span / x_span * y_scale


def align_x_axis_to_y(axes_grp: VGroup, axes: Axes, y: float = 0) -> None:
    """Shift axes so the horizontal x-axis (y=0) sits at the given screen y."""
    origin_y = axes.c2p(0, 0)[1]
    axes_grp.shift([0, y - origin_y, 0])


def plot_on_axes(
    axes: Axes,
    func,
    x_range: tuple[float, float],
    *,
    x_step: float = 0.01,
    **kwargs,
) -> object:
    """Plot a function in the sample's red style."""
    x_min, x_max = x_range
    return axes.plot(
        func,
        x_range=[x_min, x_max, x_step],
        color=kwargs.pop("color", PLOT_COLOR),
        stroke_width=kwargs.pop("stroke_width", 2.5),
        **kwargs,
    )
