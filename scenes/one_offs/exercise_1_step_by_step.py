"""Beginner-friendly handwritten soft cream notebook version of exercise 1."""

from dataclasses import dataclass
from pathlib import Path

from manim import DOWN, LEFT, RIGHT, UP, AddTextLetterByLetter, Create, Group, ImageMobject, Indicate, LaggedStart, Line, MathTex, VGroup, Write, config

from manim_videos.style import paper_gap_y, paper_text, paper_text_y, school_paper_sheet
from manim_videos.templates import VerticalMathScene

TEXT_LEFT_BUFF = 1.75
FORMULA_LEFT_BUFF = 2.25
AUDIO_TRACK = Path(__file__).resolve().parents[2] / "media" / "audio" / "tranquil_mindscape_ex1.wav"
SHEET_LOGO_IMAGE = Path(__file__).resolve().parents[2] / "media" / "branding" / "piscroll-sheet-logo.png"
CORNER_BOOKS_IMAGE = (
    Path(__file__).resolve().parents[2] / "assets" / "decoration" / "options" / "02-stack-books-4.png"
)
CORNER_BOOKS_HEIGHT = 2.55
CORNER_PAD_RIGHT = 0.52
CORNER_PAD_BOTTOM = 0.48


@dataclass(frozen=True)
class NotebookTheme:
    """Palette for a notebook-style lesson scene."""

    desk_color: str
    paper_bg_color: str
    page_stroke_color: str
    line_color: str
    margin_color: str
    shadow_color: str
    ink_color: str
    title_accent: str
    rule_color: str
    negative_color: str
    positive_color: str
    highlight_color: str
    line_opacity: float = 0.6
    margin_opacity: float = 0.75


SOFT_CREAM_THEME = NotebookTheme(
    desk_color="#D4CEC1",
    paper_bg_color="#F3F0E8",
    page_stroke_color="#D6CCB8",
    line_color="#708FAE",
    margin_color="#A76767",
    shadow_color="#A79C89",
    ink_color="#211C18",
    title_accent="#355E8E",
    rule_color="#3C648B",
    negative_color="#A24438",
    positive_color="#245F4A",
    highlight_color="#8A5D18",
)


def place_text_in_gap(mob, line_index: int, *, left_buff: float = TEXT_LEFT_BUFF) -> None:
    """Place handwritten text slightly above the lower ruled line."""
    mob.set_y(paper_text_y(line_index) + mob.height / 2)
    mob.to_edge(LEFT, buff=left_buff)


def place_formula_in_gap(mob, line_index: int, *, left_buff: float = FORMULA_LEFT_BUFF) -> None:
    """Place formulas centered between two ruled lines."""
    mob.set_y(paper_gap_y(line_index))
    mob.to_edge(LEFT, buff=left_buff)


class Exercise1NotebookBase(VerticalMathScene):
    """Explain why -60 + 320 becomes +260 for beginners."""

    THEME = SOFT_CREAM_THEME

    def make_corner_decoration(self, page) -> Group:
        """Quiet school-themed accent for the bottom-right corner."""
        books = ImageMobject(str(CORNER_BOOKS_IMAGE))
        books.height = CORNER_BOOKS_HEIGHT
        books.set_opacity(0.62)

        corner = page.get_corner(DOWN + RIGHT)
        books.move_to(
            corner
            + LEFT * (books.width / 2 + CORNER_PAD_RIGHT)
            + UP * (books.height / 2 + CORNER_PAD_BOTTOM)
        )

        return Group(books)

    def make_sheet(self) -> Group:
        """Create one themed notebook page."""
        theme = self.THEME
        base_sheet = school_paper_sheet(
            background_color=theme.paper_bg_color,
            page_stroke_color=theme.page_stroke_color,
            line_color=theme.line_color,
            margin_color=theme.margin_color,
            shadow_color=theme.shadow_color,
            line_opacity=theme.line_opacity,
            margin_opacity=theme.margin_opacity,
        )
        page = base_sheet[1]

        watermark = ImageMobject(str(SHEET_LOGO_IMAGE))
        watermark.width = 5.15
        watermark.set_opacity(0.085)
        watermark.move_to(page.get_center() + [0.12, -0.18, 0])

        logo = ImageMobject(str(SHEET_LOGO_IMAGE))
        logo.width = 2.35
        logo.set_opacity(0.78)
        logo.move_to(
            [
                page.get_right()[0] - logo.width / 2 - 0.32,
                page.get_top()[1] - logo.height / 2 - 0.28,
                0,
            ]
        )
        corner_decoration = self.make_corner_decoration(page)

        return Group(
            base_sheet[0],
            base_sheet[1],
            watermark,
            base_sheet[2],
            base_sheet[3],
            corner_decoration,
            logo,
        )

    def make_paper_text(self, text: str, *, font_size: float, color: str | None = None):
        """Theme-aware handwriting helper."""
        return paper_text(
            text,
            font_size=font_size,
            color=color or self.THEME.ink_color,
        )

    def make_story_line(self, label: str, amount_latex: str, color: str) -> VGroup:
        """One handwritten sentence with a colored amount at the end."""
        label_text = self.make_paper_text(label, font_size=28)
        amount_tex = MathTex(amount_latex, font_size=40, color=color)
        line = VGroup(label_text, amount_tex).arrange(RIGHT, buff=0.18)
        amount_tex.set_y(label_text.get_center()[1])
        return line

    def make_heading(self, text: str) -> tuple[object, object]:
        """Page heading and underline."""
        heading = self.make_paper_text(text, font_size=42, color=self.THEME.title_accent)
        place_text_in_gap(heading, 0, left_buff=1.25)
        underline_y = heading.get_bottom()[1] - 0.08
        underline = Line(
            [heading.get_left()[0] + 0.04, underline_y, 0],
            [heading.get_right()[0] - 0.04, underline_y, 0],
            color=self.THEME.title_accent,
            stroke_width=3,
        )
        return heading, underline

    def play_text_write(self, text_mob, *, time_per_char: float = 0.045, run_time: float | None = None) -> None:
        """Animate text like it is written with a pen."""
        self.play(
            AddTextLetterByLetter(
                text_mob,
                time_per_char=time_per_char,
                run_time=run_time,
            )
        )

    def play_math_write(self, math_mob, *, run_time: float = 1.2, lag_ratio: float = 0.22) -> None:
        """Animate math in small pen-like chunks."""
        self.play(
            LaggedStart(
                *(Write(part) for part in math_mob),
                lag_ratio=lag_ratio,
                run_time=run_time,
            )
        )

    def play_story_write(self, story_line: VGroup, *, run_time: float = 1.45) -> None:
        """Write a story sentence, then its amount."""
        self.play(
            LaggedStart(
                AddTextLetterByLetter(story_line[0], time_per_char=0.04),
                Write(story_line[1]),
                lag_ratio=0.55,
                run_time=run_time,
            )
        )

    def turn_page(self, current_sheet: VGroup, next_sheet: VGroup, *, run_time: float = 1.1) -> None:
        """Slide to a new sheet when one page gets too crowded."""
        shift = config.frame_width + 1.2
        next_sheet.shift(RIGHT * shift)
        self.add(next_sheet)
        self.play(
            current_sheet.animate.shift(LEFT * shift),
            next_sheet.animate.shift(LEFT * shift),
            run_time=run_time,
        )
        self.remove(current_sheet)

    def construct(self) -> None:
        theme = self.THEME
        self.camera.background_color = theme.desk_color
        # Keep the background music subtle so it supports focus instead of competing with the lesson.
        self.add_sound(str(AUDIO_TRACK), gain=-20)

        page_1 = self.make_sheet()
        page_2 = self.make_sheet()

        title_1, underline_1 = self.make_heading("Ejercicio 1")
        problem_header = self.make_paper_text("Problema:", font_size=28, color=theme.title_accent)
        problem_line_1 = self.make_paper_text(
            "Una deuda se escribe con signo negativo.",
            font_size=24,
        )
        problem_line_2 = self.make_paper_text(
            "Pedro empieza con una deuda de 60 Bs.",
            font_size=24,
        )
        problem_line_3 = self.make_paper_text(
            "Después recibe 320 Bs.",
            font_size=24,
        )
        problem_numbers = MathTex(r"-60", r"\qquad", r"+320", font_size=40)
        problem_numbers.set_color(theme.ink_color)
        problem_numbers[0].set_color(theme.negative_color)
        problem_numbers[2].set_color(theme.positive_color)
        problem_question = self.make_paper_text(
            "¿Cuál es su capital final?",
            font_size=26,
        )
        translation_header = self.make_paper_text("Traducción:", font_size=28, color=theme.title_accent)
        rule_1 = self.make_paper_text(
            "Deuda = negativo | entra dinero = positivo",
            font_size=24,
            color=theme.rule_color,
        )
        debt_line = self.make_story_line("Pedro empieza con", r"-60\ \text{Bs.}", theme.negative_color)
        income_line = self.make_story_line("Luego recibe", r"+320\ \text{Bs.}", theme.positive_color)
        title_2, underline_2 = self.make_heading("Resolución")
        operation = MathTex(r"-60", r"+", r"320", font_size=46)
        operation.set_color(theme.ink_color)
        operation[0].set_color(theme.negative_color)
        operation[2].set_color(theme.positive_color)
        solve_rule = self.make_paper_text(
            "Signos distintos: restamos",
            font_size=25,
            color=theme.rule_color,
        )
        compare = MathTex(r"320", r">", r"60", font_size=38)
        compare.set_color(theme.ink_color)
        compare[0].set_color(theme.positive_color)
        compare[2].set_color(theme.negative_color)
        sign_rule = self.make_paper_text(
            "Gana el signo del número mayor: +",
            font_size=25,
            color=theme.rule_color,
        )
        reduced = MathTex(r"320", r"-", r"60", r"=", r"260", font_size=46)
        reduced.set_color(theme.ink_color)
        reduced[0].set_color(theme.positive_color)
        reduced[2].set_color(theme.negative_color)
        reduced[4].set_color(theme.highlight_color)
        final_result = MathTex(
            r"-60",
            r"+",
            r"320",
            r"=",
            r"+260",
            r"\ \text{Bs.}",
            font_size=48,
        )
        final_result.set_color(theme.ink_color)
        final_result[0].set_color(theme.negative_color)
        final_result[2].set_color(theme.positive_color)
        final_result[4].set_color(theme.positive_color)
        closing_text = self.make_paper_text(
            "Pedro termina con capital positivo.",
            font_size=26,
        )

        for mob, line_index in (
            (problem_header, 2),
            (problem_line_1, 3),
            (problem_line_2, 4),
            (problem_line_3, 5),
            (problem_question, 7),
            (translation_header, 8),
            (rule_1, 9),
            (debt_line, 10),
            (income_line, 11),
        ):
            place_text_in_gap(mob, line_index)
        for mob, line_index in (
            (problem_numbers, 6),
        ):
            place_formula_in_gap(mob, line_index)
        for mob, line_index in (
            (solve_rule, 3),
            (sign_rule, 6),
            (closing_text, 12),
        ):
            place_text_in_gap(mob, line_index)
        for mob, line_index in (
            (operation, 2),
            (compare, 4),
            (reduced, 8),
            (final_result, 10),
        ):
            place_formula_in_gap(mob, line_index)

        self.add(page_1)
        self.play_text_write(title_1, time_per_char=0.05)
        self.play(Create(underline_1), run_time=0.35)
        self.play_text_write(problem_header, time_per_char=0.045)
        self.play_text_write(problem_line_1, time_per_char=0.03)
        self.play_text_write(problem_line_2, time_per_char=0.03)
        self.play_text_write(problem_line_3, time_per_char=0.03)
        self.play_math_write(problem_numbers, run_time=1.2)
        self.play_text_write(problem_question, time_per_char=0.04)
        self.play_text_write(translation_header, time_per_char=0.045)
        self.play_text_write(rule_1, time_per_char=0.025)
        self.play_story_write(debt_line, run_time=1.55)
        self.play(Indicate(debt_line[1], color=theme.negative_color, scale_factor=1.06), run_time=0.7)
        self.play_story_write(income_line, run_time=1.55)
        self.play(Indicate(income_line[1], color=theme.positive_color, scale_factor=1.06), run_time=0.7)

        sheet_1 = Group(
            page_1,
            title_1,
            underline_1,
            problem_header,
            problem_line_1,
            problem_line_2,
            problem_line_3,
            problem_numbers,
            problem_question,
            translation_header,
            rule_1,
            debt_line,
            income_line,
        )

        self.turn_page(sheet_1, page_2, run_time=1.1)
        self.play_text_write(title_2, time_per_char=0.05)
        self.play(Create(underline_2), run_time=0.35)
        self.play_math_write(operation, run_time=1.15)
        self.play_text_write(solve_rule, time_per_char=0.03)
        self.play_math_write(compare, run_time=0.9)
        self.play(Indicate(compare[0], color=theme.highlight_color, scale_factor=1.08), run_time=0.6)
        self.play_text_write(sign_rule, time_per_char=0.03)
        self.play(Indicate(sign_rule, color=theme.positive_color, scale_factor=1.03), run_time=0.55)
        self.play_math_write(reduced, run_time=1.0)
        self.play_math_write(final_result, run_time=1.15)
        self.play(Indicate(final_result[4], color=theme.highlight_color, scale_factor=1.08), run_time=0.6)
        self.play_text_write(closing_text, time_per_char=0.04)
        self.wait(2)


class Exercise1StepByStep(Exercise1NotebookBase):
    """Default low-glare notebook variant."""

    THEME = SOFT_CREAM_THEME


class Exercise1SoftCream(Exercise1NotebookBase):
    """Explicit soft cream render."""

    THEME = SOFT_CREAM_THEME
