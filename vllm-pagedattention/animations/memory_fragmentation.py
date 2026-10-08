from manim import *

# ==============================================================================
# CONFIGURATION & STYLE CONSTANTS
# ==============================================================================
# Scene Output Settings
config.pixel_width = 3840
config.pixel_height = 2160
config.frame_rate = 60
config.background_color = "#0B1020"

# Global Presentation Palette
COLOR_BG = "#0B1020"              # Global background
COLOR_PANEL = "#121A2B"           # Unallocated / dark slot background
COLOR_BORDER = "#1F2937"          # Slot borders and grid outlines
COLOR_TEXT_PRIMARY = "#F8FAFC"    # Crisp white primary text
COLOR_TEXT_SECONDARY = "#94A3B8"  # Secondary label text
COLOR_CYAN = "#22D3EE"            # Accent cyan
COLOR_TEAL = "#2DD4BF"            # Accent teal (throughput)
COLOR_CORAL = "#FB7185"           # Active allocations & wasted memory
COLOR_CORAL_MUTED = "#2A1520"      # Internal fragmentation slot fill
COLOR_AMBER = "#F59E0B"           # Amber emphasis (Reservation, warning)

# Typography
FONT_MONO = "Courier New"         # Standard monospaced font
FONT_SANS = "Arial"               # Standard clean sans-serif font
FONT_SIZE_TITLE = 22              # Header title ("GPU MEMORY")
FONT_SIZE_LABEL = 16              # Request labels ("Request A", "Request B")
FONT_SIZE_SUBTEXT = 14            # Annotations ("reserved for future tokens")
FONT_SIZE_CALLOUT = 26            # Mid-phase callout ("Free memory ≠ usable memory")
FONT_SIZE_FINAL = 24              # Final takeaway statement

# Memory Bar Geometry
NUM_SLOTS = 16
TOTAL_BAR_WIDTH = 12.0
SLOT_PITCH = TOTAL_BAR_WIDTH / NUM_SLOTS
SLOT_WIDTH = SLOT_PITCH - 0.04
SLOT_HEIGHT = 1.05
SLOT_CORNER_RADIUS = 0.06
BAR_CENTER_Y = 0.25

# Phase Durations (Tuned to achieve ~19.5 - 20.5s total animation length)
DUR_TITLE_INTRO = 1.2
DUR_ALLOC_A = 1.2
DUR_ALLOC_B = 0.9
DUR_RESERVE = 1.0
DUR_INTERNAL_FRAG = 1.0
DUR_DEALLOC_B = 0.9
DUR_EXTERNAL_FRAG = 0.9
DUR_REQUEST_C_MOVE = 1.0
DUR_FAIL_PULSE = 0.9
DUR_CALLOUT = 1.0
DUR_FINAL_TRANSITION = 1.0
DUR_FINAL_HOLD = 2.5


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def create_slot(
    x_pos: float,
    y_pos: float = BAR_CENTER_Y,
    fill_color: str = COLOR_PANEL,
    stroke_color: str = COLOR_BORDER,
    fill_opacity: float = 1.0,
    stroke_width: float = 1.5,
) -> RoundedRectangle:
    """Creates a single memory slot with distinct outlines."""
    slot = RoundedRectangle(
        corner_radius=SLOT_CORNER_RADIUS,
        width=SLOT_WIDTH,
        height=SLOT_HEIGHT,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    slot.move_to([x_pos, y_pos, 0.0])
    return slot


def create_hatched_slot(x_pos: float, y_pos: float = BAR_CENTER_Y) -> VGroup:
    """Creates a slot styled to visibly represent internal fragmentation."""
    base = RoundedRectangle(
        corner_radius=SLOT_CORNER_RADIUS,
        width=SLOT_WIDTH,
        height=SLOT_HEIGHT,
        fill_color=COLOR_CORAL_MUTED,
        fill_opacity=1.0,
        stroke_color=COLOR_CORAL,
        stroke_width=1.5,
    )
    base.move_to([x_pos, y_pos, 0.0])
    
    # Diagonal cross hatch lines signifying allocated but unused memory
    p1 = base.get_corner(DL) + RIGHT * 0.14
    p2 = base.get_corner(UR) + LEFT * 0.14
    hatch1 = Line(p1, p2, stroke_color=COLOR_CORAL, stroke_width=1.2, stroke_opacity=0.65)
    
    p3 = base.get_corner(UL) + RIGHT * 0.14
    p4 = base.get_corner(DR) + LEFT * 0.14
    hatch2 = Line(p3, p4, stroke_color=COLOR_CORAL, stroke_width=1.2, stroke_opacity=0.65)
    
    return VGroup(base, hatch1, hatch2)


def get_slot_x(idx: int) -> float:
    """Returns the center x-coordinate for a slot index (0 to NUM_SLOTS - 1)."""
    start_x = -TOTAL_BAR_WIDTH / 2.0 + SLOT_PITCH / 2.0
    return start_x + idx * SLOT_PITCH


def create_bracket_with_label(
    start_idx: int,
    end_idx: int,
    text: str,
    color: str = COLOR_CORAL,
    direction: np.ndarray = UP,
    buff: float = 0.16,
) -> VGroup:
    """Creates an aligned bracket and label spanning a range of slots."""
    x_left = get_slot_x(start_idx) - SLOT_WIDTH / 2.0
    x_right = get_slot_x(end_idx) + SLOT_WIDTH / 2.0
    y_anchor = BAR_CENTER_Y + (SLOT_HEIGHT / 2.0) * direction[1]
    
    bracket_line = Line(
        start=[x_left, y_anchor + direction[1] * buff, 0.0],
        end=[x_right, y_anchor + direction[1] * buff, 0.0],
        stroke_color=color,
        stroke_width=1.8,
    )
    tick_left = Line(
        start=[x_left, y_anchor + direction[1] * (buff - 0.08), 0.0],
        end=[x_left, y_anchor + direction[1] * (buff + 0.08), 0.0],
        stroke_color=color,
        stroke_width=1.8,
    )
    tick_right = Line(
        start=[x_right, y_anchor + direction[1] * (buff - 0.08), 0.0],
        end=[x_right, y_anchor + direction[1] * (buff + 0.08), 0.0],
        stroke_color=color,
        stroke_width=1.8,
    )
    
    label = Text(text, font=FONT_MONO, font_size=FONT_SIZE_LABEL, color=color)
    label.next_to(bracket_line, direction, buff=0.12)
    
    return VGroup(bracket_line, tick_left, tick_right, label)


def create_cross_icon(size: float = 0.22, color: str = COLOR_CORAL) -> VGroup:
    """Creates a geometric cross (X) without relying on system font glyphs."""
    l1 = Line(start=[-size / 2.0, -size / 2.0, 0.0], end=[size / 2.0, size / 2.0, 0.0], stroke_color=color, stroke_width=2.5)
    l2 = Line(start=[-size / 2.0, size / 2.0, 0.0], end=[size / 2.0, -size / 2.0, 0.0], stroke_color=color, stroke_width=2.5)
    return VGroup(l1, l2)


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class MemoryFragmentation(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # PHASE 1 — EMPTY MEMORY
        # ----------------------------------------------------------------------
        title = Text("GPU MEMORY", font=FONT_MONO, font_size=FONT_SIZE_TITLE, color=COLOR_TEXT_PRIMARY)
        title.move_to([0.0, 2.75, 0.0])

        # Outer bar backdrop container
        outer_container = RoundedRectangle(
            corner_radius=0.10,
            width=TOTAL_BAR_WIDTH + 0.16,
            height=SLOT_HEIGHT + 0.16,
            fill_color=COLOR_BG,
            fill_opacity=0.0,
            stroke_color=COLOR_BORDER,
            stroke_width=1.5,
        )
        outer_container.move_to([0.0, BAR_CENTER_Y, 0.0])

        # Initialize 16 equal slots, dark and empty
        slots = [create_slot(get_slot_x(i)) for i in range(NUM_SLOTS)]

        self.play(
            FadeIn(title, shift=UP * 0.15),
            Create(outer_container),
            LaggedStart(*[FadeIn(s, shift=UP * 0.10) for s in slots], lag_ratio=0.04),
            run_time=DUR_TITLE_INTRO,
        )
        self.wait(0.4)

        # ----------------------------------------------------------------------
        # PHASE 2 — REQUEST A (8 Contiguous Coral Slots)
        # ----------------------------------------------------------------------
        req_a_bracket = create_bracket_with_label(
            start_idx=0,
            end_idx=7,
            text="Request A",
            color=COLOR_CORAL,
            direction=UP,
            buff=0.18,
        )

        slots_a_active = [
            create_slot(
                get_slot_x(i),
                fill_color=COLOR_CORAL,
                stroke_color=COLOR_CORAL,
                fill_opacity=0.90,
            )
            for i in range(8)
        ]

        self.play(
            FadeIn(req_a_bracket, shift=UP * 0.12),
            LaggedStart(
                *[Transform(slots[i], slots_a_active[i]) for i in range(8)],
                lag_ratio=0.08,
            ),
            run_time=DUR_ALLOC_A,
        )
        self.wait(0.4)

        # ----------------------------------------------------------------------
        # PHASE 3 — REQUEST B (4 Contiguous Coral Slots immediately after A)
        # ----------------------------------------------------------------------
        req_b_bracket = create_bracket_with_label(
            start_idx=8,
            end_idx=11,
            text="Request B",
            color=COLOR_CORAL,
            direction=UP,
            buff=0.18,
        )

        slots_b_active = [
            create_slot(
                get_slot_x(i),
                fill_color=COLOR_CORAL,
                stroke_color=COLOR_CORAL,
                fill_opacity=0.90,
            )
            for i in range(8, 12)
        ]

        self.play(
            FadeIn(req_b_bracket, shift=UP * 0.12),
            LaggedStart(
                *[Transform(slots[i], slots_b_active[i - 8]) for i in range(8, 12)],
                lag_ratio=0.08,
            ),
            run_time=DUR_ALLOC_B,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 4 — RESERVATION WASTE
        # ----------------------------------------------------------------------
        # Coral-outlined region around unused portion of Request A (slots 4..7)
        x_left_res = get_slot_x(4) - SLOT_WIDTH / 2.0
        x_right_res = get_slot_x(7) + SLOT_WIDTH / 2.0
        w_res = x_right_res - x_left_res
        
        reservation_box = RoundedRectangle(
            corner_radius=0.08,
            width=w_res + 0.08,
            height=SLOT_HEIGHT + 0.08,
            fill_color=COLOR_BG,
            fill_opacity=0.0,
            stroke_color=COLOR_CORAL,
            stroke_width=2.4,
        )
        reservation_box.move_to([(x_left_res + x_right_res) / 2.0, BAR_CENTER_Y, 0.0])

        reservation_sublabel = Text(
            "reserved for future tokens",
            font=FONT_MONO,
            font_size=FONT_SIZE_SUBTEXT,
            color=COLOR_CORAL,
        )
        reservation_sublabel.next_to(reservation_box, DOWN, buff=0.22)

        reservation_header = Text(
            "Reservation",
            font=FONT_MONO,
            font_size=FONT_SIZE_LABEL + 2,
            color=COLOR_AMBER,
        )
        reservation_header.move_to([(x_left_res + x_right_res) / 2.0, 2.05, 0.0])

        self.play(
            Create(reservation_box),
            FadeIn(reservation_sublabel, shift=DOWN * 0.10),
            FadeIn(reservation_header, shift=UP * 0.10),
            run_time=DUR_RESERVE,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 5 — INTERNAL FRAGMENTATION
        # ----------------------------------------------------------------------
        internal_frag_label = Text(
            "Internal fragmentation",
            font=FONT_MONO,
            font_size=FONT_SIZE_LABEL + 2,
            color=COLOR_CORAL,
        )
        internal_frag_label.move_to([(x_left_res + x_right_res) / 2.0, 2.05, 0.0])

        hatched_slots = [create_hatched_slot(get_slot_x(i)) for i in range(4, 8)]

        self.play(
            FadeOut(reservation_box),
            FadeOut(reservation_sublabel),
            Transform(reservation_header, internal_frag_label),
            LaggedStart(
                *[Transform(slots[i], hatched_slots[i - 4]) for i in range(4, 8)],
                lag_ratio=0.08,
            ),
            run_time=DUR_INTERNAL_FRAG,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 6 — REQUEST B FINISHES
        # ----------------------------------------------------------------------
        free_slots_b = [
            create_slot(
                get_slot_x(i),
                fill_color=COLOR_PANEL,
                stroke_color=COLOR_BORDER,
                fill_opacity=1.0,
            )
            for i in range(8, 12)
        ]

        self.play(
            FadeOut(req_b_bracket, shift=UP * 0.10),
            LaggedStart(
                *[Transform(slots[i], free_slots_b[i - 8]) for i in range(8, 12)],
                lag_ratio=0.06,
            ),
            run_time=DUR_DEALLOC_B,
        )
        self.wait(0.4)

        # ----------------------------------------------------------------------
        # PHASE 7 — EXTERNAL FRAGMENTATION & REQUEST C FAILS TO FIT
        # ----------------------------------------------------------------------
        # Subtle pulse over scattered free regions
        external_frag_label = Text(
            "External fragmentation",
            font=FONT_MONO,
            font_size=FONT_SIZE_LABEL + 2,
            color=COLOR_CYAN,
        )
        external_frag_label.move_to([get_slot_x(10), 2.05, 0.0])

        pulse_boxes = [
            RoundedRectangle(
                corner_radius=0.08,
                width=(SLOT_PITCH * 4) - 0.04,
                height=SLOT_HEIGHT + 0.08,
                fill_color=COLOR_CYAN,
                fill_opacity=0.15,
                stroke_color=COLOR_CYAN,
                stroke_width=2.0,
            ).move_to([(get_slot_x(8) + get_slot_x(11)) / 2.0, BAR_CENTER_Y, 0.0]),
            RoundedRectangle(
                corner_radius=0.08,
                width=(SLOT_PITCH * 4) - 0.04,
                height=SLOT_HEIGHT + 0.08,
                fill_color=COLOR_CYAN,
                fill_opacity=0.15,
                stroke_color=COLOR_CYAN,
                stroke_width=2.0,
            ).move_to([(get_slot_x(12) + get_slot_x(15)) / 2.0, BAR_CENTER_Y, 0.0]),
        ]

        # Transition header cleanly to External Fragmentation
        self.play(
            FadeOut(reservation_header),
            FadeIn(external_frag_label, shift=UP * 0.10),
            Create(pulse_boxes[0]),
            Create(pulse_boxes[1]),
            run_time=DUR_EXTERNAL_FRAG,
        )

        # Introduce Request C requiring 5 contiguous slots
        req_c_blocks = [
            RoundedRectangle(
                corner_radius=SLOT_CORNER_RADIUS,
                width=SLOT_WIDTH,
                height=0.75,
                fill_color=COLOR_CYAN,
                fill_opacity=0.90,
                stroke_color=COLOR_CYAN,
                stroke_width=1.5,
            )
            for _ in range(5)
        ]
        req_c_row = VGroup(*req_c_blocks).arrange(RIGHT, buff=0.04)
        req_c_text = Text("Request C (needs 5 contiguous slots)", font=FONT_MONO, font_size=FONT_SIZE_SUBTEXT, color=COLOR_TEXT_PRIMARY)
        req_c_text.next_to(req_c_row, DOWN, buff=0.14)
        req_c_group = VGroup(req_c_row, req_c_text)
        req_c_group.move_to([1.50, -1.35, 0.0])

        self.play(
            FadeIn(req_c_group, shift=UP * 0.15),
            run_time=0.6,
        )

        # Move Request C toward the 4-slot free gap (slots 8..11)
        target_fit_x = (get_slot_x(8) + get_slot_x(12)) / 2.0
        self.play(
            req_c_group.animate.move_to([target_fit_x, -0.65, 0.0]),
            run_time=DUR_REQUEST_C_MOVE,
            rate_func=smooth,
        )

        # Clean failure indicator (cross icon + text, guaranteed no missing glyphs)
        cross_icon = create_cross_icon(size=0.22, color=COLOR_CORAL)
        fail_text = Text("DOES NOT FIT", font=FONT_MONO, font_size=15, color=COLOR_CORAL)
        fail_group = VGroup(cross_icon, fail_text).arrange(RIGHT, buff=0.12)
        fail_group.next_to(req_c_group, DOWN, buff=0.12)

        self.play(
            req_c_row.animate.set_color(COLOR_CORAL),
            FadeIn(fail_group, shift=UP * 0.08),
            run_time=DUR_FAIL_PULSE,
        )
        self.wait(0.35)

        # Callout: "Free memory ≠ usable memory"
        callout_not_equal = Text(
            "Free memory ≠ usable memory",
            font=FONT_MONO,
            font_size=FONT_SIZE_CALLOUT,
            color=COLOR_AMBER,
        )
        callout_not_equal.move_to([0.0, -1.95, 0.0])

        self.play(
            FadeIn(callout_not_equal, shift=UP * 0.15),
            run_time=DUR_CALLOUT,
        )
        self.wait(0.7)

        # ----------------------------------------------------------------------
        # PHASE 8 — FINAL MESSAGE
        # ----------------------------------------------------------------------
        # Fade detailed labels while keeping the fragmented memory bar persistent
        self.play(
            FadeOut(req_a_bracket),
            FadeOut(external_frag_label),
            FadeOut(pulse_boxes[0]),
            FadeOut(pulse_boxes[1]),
            FadeOut(req_c_group),
            FadeOut(fail_group),
            FadeOut(callout_not_equal),
            run_time=DUR_FINAL_TRANSITION,
        )

        # Final emphasis statement:
        # "Wasted memory → fewer requests fit → lower throughput"
        part1 = Text("Wasted memory ", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_CORAL)
        arrow1 = Text("→", font=FONT_SANS, font_size=FONT_SIZE_FINAL + 2, color=COLOR_AMBER)
        part2 = Text(" fewer requests fit ", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_TEXT_PRIMARY)
        arrow2 = Text("→", font=FONT_SANS, font_size=FONT_SIZE_FINAL + 2, color=COLOR_AMBER)
        part3 = Text(" lower ", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_TEXT_PRIMARY)
        part4 = Text("throughput", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_TEAL)

        final_statement = VGroup(part1, arrow1, part2, arrow2, part3, part4).arrange(RIGHT, buff=0.10)
        final_statement.move_to([0.0, -2.40, 0.0])

        self.play(
            FadeIn(final_statement, shift=UP * 0.18),
            run_time=1.0,
        )

        # Hold the final stable composition for at least 2 seconds
        self.wait(DUR_FINAL_HOLD)
