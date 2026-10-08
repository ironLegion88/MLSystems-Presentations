from manim import *

BG = "#0B1020"
PANEL = "#121A2B"
TEXT = "#F8FAFC"
SECONDARY = "#94A3B8"
BORDER = "#1F2937"
CYAN = "#22D3EE"
TEAL = "#2DD4BF"


class Slide14EvaluationMatrix(Scene):
    def construct(self):
        self.camera.background_color = BG

        title = Text(
            "Evaluation configurations",
            font="Aptos Display",
            weight=SEMIBOLD,
            color=TEXT,
        ).scale(0.58).to_edge(UP, buff=0.65)

        headers = [
            "MODEL",
            "GPUs",
            "TOTAL GPU MEMORY",
            "PARAMETER SIZE",
            "KV-CACHE MEMORY",
        ]

        rows = [
            ["OPT-13B", "1× A100", "40 GB", "26 GB", "12 GB"],
            ["OPT-66B", "4× A100", "160 GB", "132 GB", "21 GB"],
            ["OPT-175B", "8× A100-80GB", "640 GB", "346 GB", "264 GB"],
        ]

        table = Table(
            rows,
            col_labels=[
                Text(h, font="Aptos", weight=SEMIBOLD, color=CYAN).scale(0.21)
                for h in headers
            ],
            include_outer_lines=True,
            line_config={"stroke_color": BORDER, "stroke_width": 1},
            element_to_mobject=lambda x: Text(
                str(x),
                font="Cascadia Mono",
                color=TEXT,
            ).scale(0.23),
        )

        table.scale(0.75)
        table.next_to(title, DOWN, buff=0.6)

        note = Text(
            "A100-based evaluation across three OPT model sizes",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.25).next_to(table, DOWN, buff=0.4)

        footer = Text(
            "Source: Kwon et al., SOSP 2023, Table 1",
            font="Aptos",
            color=SECONDARY,
        ).scale(0.18).to_corner(DL, buff=0.3)

        self.add(title, table, note, footer)