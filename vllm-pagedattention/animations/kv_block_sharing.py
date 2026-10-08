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
COLOR_CYAN = "#22D3EE"            # Shared blocks, primary accent
COLOR_TEAL = "#2DD4BF"            # Sequence B continuation, efficiency
COLOR_CORAL = "#FB7185"           # Copy-on-write trigger, Sequence A divergence
COLOR_AMBER = "#F59E0B"           # Write indicators & copy particles

# Typography
FONT_SANS = "Segoe UI"
FONT_MONO = "Consolas"
FONT_SIZE_TITLE = 25
FONT_SIZE_BLOCK_TITLE = 17
FONT_SIZE_BLOCK_SUB = 12
FONT_SIZE_LABEL = 15
FONT_SIZE_STMT = 23

# Durations (seconds)
DUR_PHASE1_INTRO = 1.0
DUR_PHASE1_BLOCKS = 1.2
DUR_PHASE2_BRANCH = 1.4
DUR_COW_TRIGGER = 1.0
DUR_NEW_BLOCK_APPEAR = 1.0
DUR_COPY_CONTENTS = 1.3
DUR_REROUTE = 1.0
DUR_FINAL_STMT = 1.1
DUR_FINAL_HOLD = 3.2


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def create_kv_block(
    name: str,
    subtext: str,
    fill_color: str,
    stroke_color: str,
    text_color: str,
    width: float = 1.85,
    height: float = 0.95,
) -> VGroup:
    """Creates a styled physical KV block with primary label and subtitle."""
    box = RoundedRectangle(
        corner_radius=0.10,
        width=width,
        height=height,
        fill_color=fill_color,
        fill_opacity=0.90,
        stroke_color=stroke_color,
        stroke_width=2.0,
    )
    title = Text(name, font=FONT_MONO, font_size=FONT_SIZE_BLOCK_TITLE, color=text_color)
    sub = Text(subtext, font=FONT_SANS, font_size=FONT_SIZE_BLOCK_SUB, color=COLOR_SECONDARY)
    title.move_to(box.get_center() + UP * 0.14)
    sub.move_to(box.get_center() + DOWN * 0.18)
    return VGroup(box, title, sub)


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class KVBlockSharing(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # PHASE 1 — SHARED PROMPT
        # ----------------------------------------------------------------------
        # Top title: "Shared prompt"
        shared_prompt_title = Text("Shared prompt", font=FONT_SANS, font_size=FONT_SIZE_TITLE, color=COLOR_TEXT_WHITE)
        shared_prompt_title.move_to([0, 3.10, 0])

        # Subtitle badge under title
        shared_prompt_badge = RoundedRectangle(
            corner_radius=0.08,
            width=3.60,
            height=0.45,
            fill_color=COLOR_PANEL,
            fill_opacity=0.85,
            stroke_color=COLOR_BORDER,
            stroke_width=1.2,
        ).move_to([0, 2.45, 0])
        shared_prompt_sub = Text("Common prefix across parallel requests", font=FONT_SANS, font_size=12, color=COLOR_SECONDARY)
        shared_prompt_sub.move_to(shared_prompt_badge.get_center())
        prompt_header_group = VGroup(shared_prompt_badge, shared_prompt_sub)

        # Sequence Labels on the Left
        seq_x = -4.30
        seq_a_y = 1.15
        seq_b_y = -0.75

        seq_a_box = RoundedRectangle(
            corner_radius=0.08,
            width=2.40,
            height=0.58,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_CYAN,
            stroke_width=1.6,
        ).move_to([seq_x, seq_a_y, 0])
        seq_a_text = Text("Sequence A", font=FONT_SANS, font_size=FONT_SIZE_LABEL, color=COLOR_CYAN)
        seq_a_text.move_to(seq_a_box.get_center())
        seq_a = VGroup(seq_a_box, seq_a_text)

        seq_b_box = RoundedRectangle(
            corner_radius=0.08,
            width=2.40,
            height=0.58,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_TEAL,
            stroke_width=1.6,
        ).move_to([seq_x, seq_b_y, 0])
        seq_b_text = Text("Sequence B", font=FONT_SANS, font_size=FONT_SIZE_LABEL, color=COLOR_TEAL)
        seq_b_text.move_to(seq_b_box.get_center())
        seq_b = VGroup(seq_b_box, seq_b_text)

        # Branching connectors from prompt down to sequences
        branch_stem = Line(start=[0, 2.22, 0], end=[seq_x + 1.20, 2.22, 0], stroke_color=COLOR_BORDER, stroke_width=1.5)
        branch_fork_a = Line(start=[seq_x + 1.20, 2.22, 0], end=[seq_x, seq_a_y + 0.35, 0], stroke_color=COLOR_BORDER, stroke_width=1.5)
        branch_fork_b = Line(start=[seq_x + 1.20, 2.22, 0], end=[seq_x, seq_b_y + 0.35, 0], stroke_color=COLOR_BORDER, stroke_width=1.5)

        # Physical KV Blocks [P0] and [P1]
        p0_pos = np.array([0.40, 0.20, 0])
        p1_init_pos = np.array([3.10, 0.20, 0])

        block_p0 = create_kv_block("P0", "prefix block 0", fill_color="#0C3443", stroke_color=COLOR_CYAN, text_color=COLOR_CYAN)
        block_p0.move_to(p0_pos)

        block_p1 = create_kv_block("P1", "prefix block 1", fill_color="#0C3443", stroke_color=COLOR_CYAN, text_color=COLOR_CYAN)
        block_p1.move_to(p1_init_pos)

        # Header above physical blocks: "Shared KV blocks" in cyan
        shared_kv_label = Text("Shared KV blocks", font=FONT_SANS, font_size=15, color=COLOR_CYAN)
        shared_kv_label.move_to([1.75, 1.20, 0])

        # Arrows from Sequence A to [P0] and [P1]
        arrow_a_p0 = Arrow(
            start=seq_a_box.get_right(),
            end=block_p0[0].get_left() + UP * 0.18,
            buff=0.14,
            color=COLOR_CYAN,
            stroke_width=2.0,
            tip_length=0.15,
        )
        arrow_a_p1 = Arrow(
            start=seq_a_box.get_right(),
            end=block_p1[0].get_left() + UP * 0.20,
            buff=0.14,
            color=COLOR_CYAN,
            stroke_width=2.0,
            tip_length=0.15,
        )

        # Arrows from Sequence B to [P0] and [P1]
        arrow_b_p0 = Arrow(
            start=seq_b_box.get_right(),
            end=block_p0[0].get_left() + DOWN * 0.18,
            buff=0.14,
            color=COLOR_TEAL,
            stroke_width=2.0,
            tip_length=0.15,
        )
        arrow_b_p1 = Arrow(
            start=seq_b_box.get_right(),
            end=block_p1[0].get_left() + DOWN * 0.20,
            buff=0.14,
            color=COLOR_TEAL,
            stroke_width=2.0,
            tip_length=0.15,
        )

        # Intro Phase 1
        self.play(
            FadeIn(shared_prompt_title, shift=UP * 0.15),
            FadeIn(prompt_header_group, shift=UP * 0.10),
            run_time=DUR_PHASE1_INTRO,
        )
        self.play(
            Create(branch_stem),
            Create(branch_fork_a),
            Create(branch_fork_b),
            FadeIn(seq_a, shift=RIGHT * 0.12),
            FadeIn(seq_b, shift=RIGHT * 0.12),
            run_time=0.9,
        )
        self.play(
            FadeIn(shared_kv_label, shift=UP * 0.10),
            FadeIn(block_p0, scale=1.06),
            FadeIn(block_p1, scale=1.06),
            Create(arrow_a_p0),
            Create(arrow_a_p1),
            Create(arrow_b_p0),
            Create(arrow_b_p1),
            run_time=DUR_PHASE1_BLOCKS,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 2 — BRANCHING
        # Show visual branch: Sequence A begins generating different continuation
        # Small labels: "A writes" and "B continues"
        # ----------------------------------------------------------------------
        tag_a_write = Text("A writes", font=FONT_SANS, font_size=12, color=COLOR_CORAL)
        tag_a_write.next_to(seq_a_box, UP, buff=0.10).align_to(seq_a_box, RIGHT)

        tag_b_cont = Text("B continues", font=FONT_SANS, font_size=12, color=COLOR_TEAL)
        tag_b_cont.next_to(seq_b_box, DOWN, buff=0.10).align_to(seq_b_box, RIGHT)

        # Write attempt indicator: pulse along Sequence A's arrow toward P1
        write_pulse = Dot(point=seq_a_box.get_right(), radius=0.08, color=COLOR_CORAL)

        self.play(
            FadeIn(tag_a_write, shift=UP * 0.08),
            FadeIn(tag_b_cont, shift=DOWN * 0.08),
            seq_a_box.animate.set_stroke(color=COLOR_CORAL, width=2.2),
            arrow_a_p1.animate.set_color(COLOR_CORAL),
            MoveAlongPath(write_pulse, Line(seq_a_box.get_right(), block_p1[0].get_left())),
            run_time=DUR_PHASE2_BRANCH,
        )
        self.remove(write_pulse)
        self.wait(0.3)

        # ----------------------------------------------------------------------
        # PHASE 3 — COPY-ON-WRITE
        # Highlight shared block P1 in coral. Show exact label: "copy-on-write"
        # ----------------------------------------------------------------------
        cow_box = RoundedRectangle(
            corner_radius=0.12,
            width=2.12,
            height=1.20,
            stroke_color=COLOR_CORAL,
            stroke_width=2.5,
            fill_opacity=0.0,
        ).move_to(block_p1.get_center())

        cow_label = Text("copy-on-write", font=FONT_SANS, font_size=13, color=COLOR_CORAL)
        cow_label.next_to(cow_box, UP, buff=0.12)

        self.play(
            block_p1[0].animate.set_fill(color="#381520").set_stroke(color=COLOR_CORAL, width=2.2),
            block_p1[1].animate.set_color(COLOR_CORAL),
            Create(cow_box),
            FadeIn(cow_label, shift=UP * 0.10),
            run_time=DUR_COW_TRIGGER,
        )
        self.wait(0.4)

        # 1. Sequence A attempts to modify the shared block -> triggers CoW
        # 2. A new physical block appears: [P2]
        p2_pos = np.array([3.10, seq_a_y, 0])
        p1_final_pos = np.array([3.10, seq_b_y, 0])

        new_block_outline = RoundedRectangle(
            corner_radius=0.10,
            width=1.85,
            height=0.95,
            fill_color=COLOR_PANEL,
            fill_opacity=0.50,
            stroke_color=COLOR_CORAL,
            stroke_width=1.6,
        ).move_to(p2_pos)
        new_block_tag = Text("alloc [P2]", font=FONT_MONO, font_size=12, color=COLOR_CORAL).move_to(p2_pos)
        new_block_placeholder = VGroup(new_block_outline, new_block_tag)

        # Target arrow for B tracking P1 moving down
        arrow_b_p1_target = Arrow(
            start=seq_b_box.get_right(),
            end=np.array([3.10 - 0.92, seq_b_y, 0]),
            buff=0.14,
            color=COLOR_TEAL,
            stroke_width=2.0,
            tip_length=0.15,
        )

        self.play(
            FadeOut(cow_box),
            FadeOut(cow_label),
            FadeOut(shared_kv_label),
            FadeOut(arrow_a_p1),
            # Settle P1 downward to align with Sequence B, and animate arrow_b_p1 with it
            block_p1.animate.move_to(p1_final_pos),
            Transform(arrow_b_p1, arrow_b_p1_target),
            # New physical block placeholder appears for Sequence A
            FadeIn(new_block_placeholder, shift=UP * 0.10),
            run_time=DUR_NEW_BLOCK_APPEAR,
        )
        self.wait(0.3)

        # 3. Contents visually copy from P1 into P2
        copy_ghost = block_p1.copy().set_opacity(0.65)
        copy_arrow = Arrow(
            start=p1_final_pos + UP * 0.50,
            end=p2_pos + DOWN * 0.50,
            buff=0.08,
            color=COLOR_AMBER,
            stroke_width=2.0,
            tip_length=0.14,
        )
        copy_text = Text("copy contents", font=FONT_MONO, font_size=11, color=COLOR_AMBER).next_to(copy_arrow, RIGHT, buff=0.10)

        block_p2 = create_kv_block("P2", "private to A", fill_color="#381520", stroke_color=COLOR_CORAL, text_color=COLOR_CORAL)
        block_p2.move_to(p2_pos)

        self.play(
            Create(copy_arrow),
            FadeIn(copy_text),
            copy_ghost.animate.move_to(p2_pos),
            run_time=DUR_COPY_CONTENTS,
        )

        # Finalize P2 block and update P1 to private to B
        self.play(
            FadeOut(copy_arrow),
            FadeOut(copy_text),
            FadeOut(copy_ghost),
            FadeOut(new_block_placeholder),
            FadeIn(block_p2, scale=1.05),
            # P1 becomes private to B (Teal)
            Transform(
                block_p1[2],
                Text("private to B", font=FONT_SANS, font_size=FONT_SIZE_BLOCK_SUB, color=COLOR_SECONDARY).move_to(
                    block_p1[0].get_center() + DOWN * 0.18
                ),
            ),
            block_p1[0].animate.set_fill(color="#0C3443").set_stroke(color=COLOR_TEAL, width=2.0),
            block_p1[1].animate.set_color(COLOR_TEAL),
            run_time=0.8,
        )

        # 4. Sequence A points to P2
        # 5. Sequence B continues pointing to P1
        arrow_a_p2 = Arrow(
            start=seq_a_box.get_right(),
            end=block_p2[0].get_left(),
            buff=0.14,
            color=COLOR_CORAL,
            stroke_width=2.0,
            tip_length=0.15,
        )

        # Unambiguous shared badge over P0
        p0_shared_badge = Text("P0  remains  shared", font=FONT_SANS, font_size=13, color=COLOR_CYAN)
        p0_shared_badge.next_to(block_p0, UP, buff=0.14)

        self.play(
            Create(arrow_a_p2),
            FadeIn(p0_shared_badge, shift=UP * 0.08),
            run_time=DUR_REROUTE,
        )
        self.wait(0.6)

        # ----------------------------------------------------------------------
        # PHASE 4 — FINAL MESSAGE
        # Fade detailed arrows slightly.
        # Show: "Share what is identical; copy only when it diverges."
        # Use: cyan for "Share", coral for "copy", white for the rest.
        # ----------------------------------------------------------------------
        self.play(
            arrow_a_p0.animate.set_opacity(0.35),
            arrow_a_p2.animate.set_opacity(0.40),
            arrow_b_p0.animate.set_opacity(0.35),
            arrow_b_p1.animate.set_opacity(0.40),
            branch_stem.animate.set_opacity(0.30),
            branch_fork_a.animate.set_opacity(0.30),
            branch_fork_b.animate.set_opacity(0.30),
            run_time=0.8,
        )

        final_statement = Text(
            "Share what is identical; copy only when it diverges.",
            font=FONT_SANS,
            font_size=FONT_SIZE_STMT,
            color=COLOR_TEXT_WHITE,
            t2c={"Share": COLOR_CYAN, "copy": COLOR_CORAL},
        ).move_to([0, -2.65, 0])

        # Amber accent underline
        underline = Line(
            start=[final_statement.get_left()[0], final_statement.get_bottom()[1] - 0.14, 0],
            end=[final_statement.get_right()[0], final_statement.get_bottom()[1] - 0.14, 0],
            stroke_color=COLOR_AMBER,
            stroke_width=2.2,
        )

        self.play(
            FadeIn(final_statement, shift=UP * 0.14),
            Create(underline),
            run_time=DUR_FINAL_STMT,
        )

        # Hold final stable frame for at least 2 seconds (3.2s)
        self.wait(DUR_FINAL_HOLD)
