from manim import *

# ==============================================================================
# CONFIGURATION & STYLE CONSTANTS
# ==============================================================================
# Scene Output Settings
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60
config.background_color = "#0B1020"

# Presentation Palette
COLOR_BG = "#0B1020"              # Canvas background
COLOR_PANEL = "#121A2B"           # Card / container panel background
COLOR_BORDER = "#1F2937"          # Neutral outlines & inactive slots
COLOR_TEXT_WHITE = "#F8FAFC"      # Primary white text
COLOR_SECONDARY = "#94A3B8"       # Secondary muted slate text
COLOR_CYAN = "#22D3EE"            # GPU efficiency accent / Small
COLOR_TEAL = "#2DD4BF"            # Memory efficiency / low fragmentation
COLOR_CORAL = "#FB7185"           # High fragmentation / Large
COLOR_AMBER = "#F59E0B"           # Tradeoff accent & proposed extension tag

# Typography
FONT_SANS = "Segoe UI"
FONT_MONO = "Consolas"

# Durations (seconds)
DUR_P1_ENTER = 0.8
DUR_P1_BARS = 0.9
DUR_P1_HOLD = 1.1

DUR_P2_TRANSFORM = 1.3
DUR_P2_HOLD = 1.2

DUR_P3_CONTINUUM = 1.1
DUR_P3_HOLD = 0.9

DUR_P4_STMT1 = 0.7
DUR_P4_STMT2 = 0.7
DUR_P4_TAG = 0.6
DUR_FINAL_HOLD = 2.4


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def create_bar_meter(
    label_text: str,
    color: str,
    fill_ratio: float,
    center_y: float,
    bar_width: float = 4.40,
    bar_height: float = 0.34,
) -> tuple[VGroup, RoundedRectangle, RoundedRectangle]:
    """
    Creates an indicator row: Label on left, pill container on right, and fill bar.
    Uses .scale() on text for high-precision Pango font rasterization.
    """
    label = Text(label_text, font=FONT_SANS, color=COLOR_SECONDARY).scale(0.40)
    
    container = RoundedRectangle(
        corner_radius=0.08,
        width=bar_width,
        height=bar_height,
        fill_color=COLOR_PANEL,
        fill_opacity=0.90,
        stroke_color=COLOR_BORDER,
        stroke_width=1.6,
    ).move_to([1.20, center_y, 0])
    
    label.next_to(container, LEFT, buff=0.45)
    
    inner_pad = 0.04
    fill_w = max((bar_width - 2 * inner_pad) * fill_ratio, 0.10)
    fill_bar = RoundedRectangle(
        corner_radius=0.06,
        width=fill_w,
        height=bar_height - 2 * inner_pad,
        fill_color=color,
        fill_opacity=0.95,
        stroke_width=0,
    )
    fill_bar.match_y(container)
    fill_bar.align_to(container, LEFT).shift(RIGHT * inner_pad)
    
    meter_group = VGroup(label, container, fill_bar)
    return meter_group, container, fill_bar


def make_fill_target(
    container: RoundedRectangle,
    fill_ratio: float,
    color: str,
    bar_width: float = 4.40,
    bar_height: float = 0.34,
) -> RoundedRectangle:
    """Creates a target RoundedRectangle for transforming a fill bar."""
    inner_pad = 0.04
    fill_w = max((bar_width - 2 * inner_pad) * fill_ratio, 0.10)
    target = RoundedRectangle(
        corner_radius=0.06,
        width=fill_w,
        height=bar_height - 2 * inner_pad,
        fill_color=color,
        fill_opacity=0.95,
        stroke_width=0,
    )
    target.match_y(container)
    target.align_to(container, LEFT).shift(RIGHT * inner_pad)
    return target


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class BlockSizeTradeoff(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # PHASE 1 — SMALL BLOCKS
        # ----------------------------------------------------------------------
        # Heading: "SMALL BLOCKS"
        heading = Text("SMALL BLOCKS", font=FONT_SANS, color=COLOR_CYAN).scale(0.65)
        heading.move_to([0, 2.90, 0])

        # Sequence represented by many tiny blocks
        num_small = 12
        small_w = 0.62
        small_h = 0.56
        small_buff = 0.12
        small_blocks = VGroup()
        for i in range(num_small):
            blk = RoundedRectangle(
                corner_radius=0.06,
                width=small_w,
                height=small_h,
                fill_color="#0C3443",
                fill_opacity=0.85,
                stroke_color=COLOR_CYAN,
                stroke_width=1.6,
            )
            lbl = Text(f"b{i}", font=FONT_MONO, color=COLOR_SECONDARY).scale(0.24)
            lbl.move_to(blk.get_center())
            small_blocks.add(VGroup(blk, lbl))

        small_blocks.arrange(RIGHT, buff=small_buff)
        small_blocks.move_to([0, 1.85, 0])

        # Indicator 1: GPU efficiency (partially filled cyan bar ~35%)
        gpu_meter, gpu_container, gpu_fill = create_bar_meter(
            label_text="GPU efficiency",
            color=COLOR_CYAN,
            fill_ratio=0.35,
            center_y=0.80,
        )

        # Indicator 2: Memory efficiency (highly filled teal bar ~88%)
        mem_meter, mem_container, mem_fill = create_bar_meter(
            label_text="Memory efficiency",
            color=COLOR_TEAL,
            fill_ratio=0.88,
            center_y=0.15,
        )

        # Underneath indicator: "low fragmentation" in teal
        frag_label = Text("low fragmentation", font=FONT_SANS, color=COLOR_TEAL).scale(0.44)
        frag_label.move_to([0, -0.60, 0])

        # Intro animation Phase 1
        self.play(
            FadeIn(heading, shift=UP * 0.15),
            FadeIn(small_blocks, shift=UP * 0.10),
            run_time=DUR_P1_ENTER,
        )
        self.play(
            FadeIn(gpu_meter[0], shift=RIGHT * 0.10),
            Create(gpu_container),
            GrowFromEdge(gpu_fill, LEFT),
            FadeIn(mem_meter[0], shift=RIGHT * 0.10),
            Create(mem_container),
            GrowFromEdge(mem_fill, LEFT),
            FadeIn(frag_label, shift=UP * 0.10),
            run_time=DUR_P1_BARS,
        )
        self.wait(DUR_P1_HOLD)

        # ----------------------------------------------------------------------
        # PHASE 2 — LARGE BLOCKS
        # Transform to fewer, much larger blocks
        # ----------------------------------------------------------------------
        # Target heading: "LARGE BLOCKS" in coral
        heading_large = Text("LARGE BLOCKS", font=FONT_SANS, color=COLOR_CORAL).scale(0.65)
        heading_large.move_to(heading.get_center())

        # Large blocks: 3 large blocks spanning the same sequence width
        num_large = 3
        large_w = 2.65
        large_h = 0.56
        large_buff = 0.38
        large_blocks = VGroup()
        for i in range(num_large):
            blk = RoundedRectangle(
                corner_radius=0.08,
                width=large_w,
                height=large_h,
                fill_color="#381520",
                fill_opacity=0.85,
                stroke_color=COLOR_CORAL,
                stroke_width=1.8,
            )
            lbl = Text(f"Block {i}", font=FONT_MONO, color=COLOR_CORAL).scale(0.30)
            lbl.move_to(blk.get_center())
            large_blocks.add(VGroup(blk, lbl))

        large_blocks.arrange(RIGHT, buff=large_buff)
        large_blocks.move_to([0, 1.85, 0])

        # Target fill bars:
        # GPU efficiency -> highly filled (~88%)
        gpu_target = make_fill_target(gpu_container, fill_ratio=0.88, color=COLOR_CYAN)
        # Memory efficiency -> partially filled (~35%)
        mem_target = make_fill_target(mem_container, fill_ratio=0.35, color=COLOR_TEAL)

        # Underneath: "more fragmentation" in coral
        frag_large = Text("more fragmentation", font=FONT_SANS, color=COLOR_CORAL).scale(0.44)
        frag_large.move_to(frag_label.get_center())

        self.play(
            Transform(heading, heading_large),
            ReplacementTransform(small_blocks, large_blocks),
            Transform(gpu_fill, gpu_target),
            Transform(mem_fill, mem_target),
            Transform(frag_label, frag_large),
            run_time=DUR_P2_TRANSFORM,
        )
        self.wait(DUR_P2_HOLD)

        # ----------------------------------------------------------------------
        # PHASE 3 — TRADEOFF CONTINUUM
        # ----------------------------------------------------------------------
        # Fade out phase 1/2 elements
        phase2_group = VGroup(
            heading,
            large_blocks,
            gpu_meter[0],
            gpu_container,
            gpu_fill,
            mem_meter[0],
            mem_container,
            mem_fill,
            frag_label,
        )

        # Continuum line at y = 1.35
        cont_y = 1.35
        line_left_x = -4.20
        line_right_x = 4.20
        badge_w = 2.00
        
        # Left line segment and right line segment connecting to center badge
        cont_line_left = Line(
            start=[line_left_x, cont_y, 0],
            end=[-badge_w / 2 - 0.12, cont_y, 0],
            stroke_color=COLOR_BORDER,
            stroke_width=2.5,
        )
        cont_line_right = Line(
            start=[badge_w / 2 + 0.12, cont_y, 0],
            end=[line_right_x, cont_y, 0],
            stroke_color=COLOR_BORDER,
            stroke_width=2.5,
        )
        
        # End ticks
        tick_left = Line(
            start=[line_left_x, cont_y - 0.14, 0],
            end=[line_left_x, cont_y + 0.14, 0],
            stroke_color=COLOR_CYAN,
            stroke_width=2.5,
        )
        tick_right = Line(
            start=[line_right_x, cont_y - 0.14, 0],
            end=[line_right_x, cont_y + 0.14, 0],
            stroke_color=COLOR_CORAL,
            stroke_width=2.5,
        )

        # End labels
        lbl_small = Text("SMALL", font=FONT_SANS, color=COLOR_CYAN).scale(0.42).next_to(tick_left, UP, buff=0.18)
        lbl_large = Text("LARGE", font=FONT_SANS, color=COLOR_CORAL).scale(0.42).next_to(tick_right, UP, buff=0.18)

        # Center "tradeoff" badge in amber
        tradeoff_box = RoundedRectangle(
            corner_radius=0.10,
            width=badge_w,
            height=0.60,
            fill_color=COLOR_PANEL,
            fill_opacity=0.95,
            stroke_color=COLOR_AMBER,
            stroke_width=2.0,
        ).move_to([0, cont_y, 0])
        tradeoff_text = Text("tradeoff", font=FONT_SANS, color=COLOR_AMBER).scale(0.48).move_to(tradeoff_box.get_center())
        tradeoff_badge = VGroup(tradeoff_box, tradeoff_text)

        self.play(
            FadeOut(phase2_group, shift=UP * 0.15),
            run_time=0.6,
        )
        self.play(
            Create(cont_line_left),
            Create(cont_line_right),
            Create(tick_left),
            Create(tick_right),
            FadeIn(lbl_small, shift=UP * 0.10),
            FadeIn(lbl_large, shift=UP * 0.10),
            FadeIn(tradeoff_badge, scale=1.08),
            run_time=DUR_P3_CONTINUUM,
        )
        self.wait(DUR_P3_HOLD)

        # ----------------------------------------------------------------------
        # PHASE 4 — FINAL MESSAGE
        # ----------------------------------------------------------------------
        # Sentence 1: "Fixed block size = a compromise"
        stmt1 = Text(
            "Fixed block size = a compromise",
            font=FONT_SANS,
            color=COLOR_TEXT_WHITE,
        ).scale(0.56).move_to([0, -0.15, 0])

        # Sentence 2: "Can we adapt the block size to the workload?"
        stmt2 = Text(
            "Can we adapt the block size to the workload?",
            font=FONT_SANS,
            color=COLOR_CYAN,
        ).scale(0.48).move_to([0, -1.05, 0])

        # Label: "PROPOSED EXTENSION — NOT IN THE PAPER" in amber
        ext_tag_text = Text(
            "PROPOSED EXTENSION — NOT IN THE PAPER",
            font=FONT_SANS,
            color=COLOR_AMBER,
        ).scale(0.30)
        ext_tag_box = RoundedRectangle(
            corner_radius=0.08,
            width=ext_tag_text.width + 0.50,
            height=0.46,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_AMBER,
            stroke_width=1.5,
        ).move_to([0, -1.75, 0])
        ext_tag_text.move_to(ext_tag_box.get_center())
        ext_tag_badge = VGroup(ext_tag_box, ext_tag_text)

        self.play(
            FadeIn(stmt1, shift=UP * 0.12),
            run_time=DUR_P4_STMT1,
        )
        self.play(
            FadeIn(stmt2, shift=UP * 0.12),
            run_time=DUR_P4_STMT2,
        )
        self.play(
            FadeIn(ext_tag_badge, shift=UP * 0.10),
            run_time=DUR_P4_TAG,
        )

        # Hold final frame for at least 2 seconds (2.4s)
        self.wait(DUR_FINAL_HOLD)
