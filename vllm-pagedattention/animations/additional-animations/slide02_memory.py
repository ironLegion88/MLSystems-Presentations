from manim import *

# ============================================================
# Shared presentation palette
# ============================================================

BG = "#0B1020"
PANEL = "#121A2B"
TEXT = "#F8FAFC"
SECONDARY = "#94A3B8"
BORDER = "#1F2937"
CYAN = "#22D3EE"
TEAL = "#2DD4BF"
CORAL = "#FB7185"
AMBER = "#F59E0B"


class Slide02Memory(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------
        title = Text(
            "The GPU is full — but much of its memory isn't useful",
            font="Aptos Display",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.62).to_edge(UP, buff=0.55)

        section = Text(
            "THE PROBLEM",
            font="Aptos",
            weight=SEMIBOLD,
            color=AMBER,
        ).scale(0.22).next_to(title, UP, buff=0.18).align_to(title, LEFT)

        self.add(section, title)

        # ----------------------------------------------------
        # Left: 40 GB memory layout
        # ----------------------------------------------------
        left_group = VGroup()

        left_heading = Text(
            "OPT-13B on NVIDIA A100",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.34)

        bar_width = 5.1
        bar_height = 0.72

        # 40 GB total
        weights_w = bar_width * 26 / 40
        kv_w = bar_width * 12 / 40
        other_w = bar_width * 2 / 40

        weights = Rectangle(
            width=weights_w,
            height=bar_height,
            fill_color=PANEL,
            fill_opacity=1,
            stroke_color=TEXT,
            stroke_width=1.5,
        )

        kv = Rectangle(
            width=kv_w,
            height=bar_height,
            fill_color=CYAN,
            fill_opacity=0.85,
            stroke_color=CYAN,
            stroke_width=1.5,
        )

        other = Rectangle(
            width=other_w,
            height=bar_height,
            fill_color=BORDER,
            fill_opacity=1,
            stroke_color=SECONDARY,
            stroke_width=1.0,
        )

        memory_bar = VGroup(weights, kv, other).arrange(RIGHT, buff=0)
        memory_bar.next_to(left_heading, DOWN, buff=0.35)

        weights_label = Text(
            "Parameters\n26 GB",
            font="Aptos",
            color=TEXT,
            line_spacing=0.8,
        ).scale(0.23).move_to(weights)

        kv_label = Text(
            "KV cache\n12 GB",
            font="Aptos",
            color=BG,
            line_spacing=0.8,
        ).scale(0.21).move_to(kv)

        other_label = Text(
            "2",
            font="Cascadia Mono",
            color=TEXT,
        ).scale(0.19).move_to(other)

        left_group.add(
            left_heading,
            memory_bar,
            weights_label,
            kv_label,
            other_label,
        )

        left_group.move_to(LEFT * 3.35 + DOWN * 0.35)

        # ----------------------------------------------------
        # Right: useful KV-cache fraction
        # ----------------------------------------------------
        right_panel = RoundedRectangle(
            width=5.7,
            height=4.0,
            corner_radius=0.14,
            stroke_color=BORDER,
            stroke_width=1.4,
            fill_color=PANEL,
            fill_opacity=0.7,
        )

        right_title = Text(
            "KV-cache utilization in existing systems",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.31).next_to(right_panel.get_top(), DOWN, buff=0.35)

        number = Text(
            "20.4–38.2%",
            font="Aptos Display",
            weight=SEMIBOLD,
            color=CORAL,
        ).scale(0.78)

        number.next_to(right_title, DOWN, buff=0.48)

        caption = Text(
            "of KV-cache memory held\nactual token states",
            font="Aptos",
            color=SECONDARY,
            line_spacing=0.95,
        ).scale(0.30).next_to(number, DOWN, buff=0.3)

        # Mini utilization bar
        bar_x = Line(
            LEFT * 2.15,
            RIGHT * 2.15,
            stroke_color=BORDER,
            stroke_width=16,
        )

        useful = Line(
            LEFT * 2.15,
            LEFT * 0.25,
            stroke_color=TEAL,
            stroke_width=16,
        )

        waste = Line(
            LEFT * 0.25,
            RIGHT * 2.15,
            stroke_color=CORAL,
            stroke_width=16,
        )

        util_bar = VGroup(bar_x, useful, waste)
        util_bar.next_to(caption, DOWN, buff=0.5)

        useful_label = Text(
            "useful",
            font="Aptos",
            color=TEAL,
        ).scale(0.21).next_to(useful, UP, buff=0.12)

        waste_label = Text(
            "wasted / unavailable",
            font="Aptos",
            color=CORAL,
        ).scale(0.21).next_to(waste, UP, buff=0.12)

        right_content = VGroup(
            right_title,
            number,
            caption,
            util_bar,
            useful_label,
            waste_label,
        )

        right_content.move_to(right_panel.get_center())

        right_group = VGroup(right_panel, right_content)
        right_group.move_to(RIGHT * 3.1 + DOWN * 0.25)

        self.add(left_group, right_group)

        footer = Text(
            "Source: Kwon et al., SOSP 2023",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.18).to_corner(DL, buff=0.3)

        self.add(footer)

        # Render with:
        # manim -pqk slide02_memory.py Slide02Memory
        # or for a single static frame:
        # manim -sqk slide02_memory.py Slide02Memory