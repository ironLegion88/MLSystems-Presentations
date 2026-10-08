from manim import *

BG = "#0B1020"
PANEL = "#121A2B"
TEXT = "#F8FAFC"
SECONDARY = "#94A3B8"
BORDER = "#1F2937"
TEAL = "#2DD4BF"
SLATE = "#64748B"


class Slide15BatchedRequests(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------
        section = Text(
            "RESULTS",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEAL,
        ).scale(0.22).to_edge(UP, buff=0.55).to_edge(LEFT, buff=0.65)

        title = Text(
            "Better memory utilization lets more requests fit",
            font="Aptos Display",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.60).next_to(section, DOWN, buff=0.18).align_to(section, LEFT)

        self.add(section, title)

        # ----------------------------------------------------
        # Left: big number
        # ----------------------------------------------------
        number = Text(
            "30.42",
            font="Aptos Display",
            weight=SEMIBOLD,
            color=TEAL,
        ).scale(1.15)

        number_label = Text(
            "average batched requests",
            font="Aptos",
            color=TEXT,
        ).scale(0.32).next_to(number, DOWN, buff=0.18)

        experiment = Text(
            "OPT-13B · ShareGPT",
            font="Cascadia Mono",
            color=SECONDARY,
        ).scale(0.23).next_to(number_label, DOWN, buff=0.22)

        left = VGroup(number, number_label, experiment)
        left.move_to(LEFT * 3.25 + DOWN * 0.25)

        # ----------------------------------------------------
        # Right: bar chart
        # ----------------------------------------------------
        values = [
            ("Orca (Max)", 7.00, SLATE),
            ("Orca (Pow2)", 9.81, SLATE),
            ("Orca (Oracle)", 13.62, SLATE),
            ("vLLM", 30.42, TEAL),
        ]

        max_value = 32.0
        bar_max_width = 5.7
        bar_height = 0.42

        chart_group = VGroup()

        for name, value, color in values:
            label = Text(
                name,
                font="Aptos",
                color=TEXT,
            ).scale(0.25)

            bar = Rectangle(
                width=bar_max_width * value / max_value,
                height=bar_height,
                fill_color=color,
                fill_opacity=0.9,
                stroke_width=0,
            )

            value_text = Text(
                f"{value:.2f}",
                font="Cascadia Mono",
                color=TEXT,
            ).scale(0.23)

            row = VGroup(label, bar, value_text)
            label.move_to(ORIGIN)
            bar.next_to(label, RIGHT, buff=0.22)
            value_text.next_to(bar, RIGHT, buff=0.18)

            chart_group.add(row)

        chart_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        chart_group.move_to(RIGHT * 2.45 + DOWN * 0.25)

        # ----------------------------------------------------
        # Bottom statement
        # ----------------------------------------------------
        statement = Text(
            "More requests in memory → larger batches → higher throughput",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.31).to_edge(DOWN, buff=0.5)

        # Color emphasis on first phrase and final phrase
        statement_parts = VGroup()

        # Rebuild statement for semantic colors
        p1 = Text(
            "More requests in memory",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEAL,
        ).scale(0.31)

        arrow1 = Text(
            " → ",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.31)

        p2 = Text(
            "larger batches",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.31)

        arrow2 = Text(
            " → ",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.31)

        p3 = Text(
            "higher throughput",
            font="Aptos",
            weight=SEMIBOLD,
            color=TEAL,
        ).scale(0.31)

        statement_parts.add(p1, arrow1, p2, arrow2, p3)
        statement_parts.arrange(RIGHT, buff=0.03)
        statement_parts.to_edge(DOWN, buff=0.47)

        self.add(left, chart_group, statement_parts)

        footer = Text(
            "Source: Kwon et al., SOSP 2023, Figure 13a",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.18).to_corner(DL, buff=0.3)

        self.add(footer)

        # Render still:
        # manim -sqk slide15_batched_requests.py Slide15BatchedRequests