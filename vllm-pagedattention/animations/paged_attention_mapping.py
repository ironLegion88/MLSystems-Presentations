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
COLOR_BG = "#0B1020"              # Canvas background
COLOR_PANEL = "#121A2B"           # Card / container panel background
COLOR_BORDER = "#1F2937"          # Container outline / grid lines
COLOR_TEXT_PRIMARY = "#F8FAFC"    # Primary white text
COLOR_TEXT_SECONDARY = "#94A3B8"  # Secondary muted slate text
COLOR_CYAN = "#22D3EE"            # Active blocks, mapping accents
COLOR_TEAL = "#2DD4BF"            # Secondary accent teal
COLOR_CORAL = "#FB7185"           # Accent coral
COLOR_AMBER = "#F59E0B"           # Attention highlight & key emphasis

# Typography
FONT_MONO = "Courier New"         # Monospaced font for tokens & systems labels
FONT_SANS = "Arial"               # Clean sans-serif font for descriptive text
FONT_SIZE_HEADER = 20             # Column headings ("Logical KV cache", etc.)
FONT_SIZE_BLOCK = 17              # Text inside blocks ("A0", "P0")
FONT_SIZE_SUBTEXT = 14            # Explanatory annotations
FONT_SIZE_TABLE = 15              # Block table text
FONT_SIZE_FINAL = 24              # Final takeaway statement

# Geometry & Coordinates
LEFT_COL_X = -4.50
CENTER_COL_X = 0.00
RIGHT_COL_X = 4.40

# Physical Memory Blocks (Vertical array of 8 blocks)
NUM_PHYSICAL_BLOCKS = 8
PHYS_BLOCK_WIDTH = 2.30
PHYS_BLOCK_HEIGHT = 0.44
PHYS_BLOCK_SPACING = 0.08
PHYS_CORNER_RADIUS = 0.06

# Logical Memory Blocks (Horizontal row of 4 blocks)
NUM_LOGICAL_BLOCKS = 4
LOGIC_BLOCK_WIDTH = 0.88
LOGIC_BLOCK_HEIGHT = 0.70
LOGIC_BLOCK_SPACING = 0.14
LOGIC_CORNER_RADIUS = 0.08

# Mapping: Logical index -> Physical index
# A0 -> P3, A1 -> P7, A2 -> P1, A3 -> P5
MAPPING = {0: 3, 1: 7, 2: 1, 3: 5}

# Durations (seconds)
DUR_PHASE1 = 1.4
DUR_PHASE2 = 1.4
DUR_SCATTER = 2.0
DUR_TABLE_INTRO = 1.6
DUR_ATTENTION_STEP = 1.15
DUR_FINAL_MOVE = 1.0
DUR_FINAL_STATEMENT = 1.2
DUR_FINAL_HOLD = 3.2


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def create_block(
    label_text: str,
    width: float,
    height: float,
    corner_radius: float,
    fill_color: str,
    stroke_color: str,
    text_color: str = COLOR_TEXT_PRIMARY,
    fill_opacity: float = 1.0,
    stroke_width: float = 1.5,
    font_size: int = FONT_SIZE_BLOCK,
) -> VGroup:
    """Creates a rectangular block with centered text."""
    rect = RoundedRectangle(
        corner_radius=corner_radius,
        width=width,
        height=height,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    text = Text(label_text, font=FONT_MONO, font_size=font_size, color=text_color)
    text.move_to(rect.get_center())
    return VGroup(rect, text)


def get_phys_y(idx: int, center_y: float = -0.15) -> float:
    """Calculates y-coordinate for physical slot idx (0 at top, 7 at bottom)."""
    total_h = NUM_PHYSICAL_BLOCKS * PHYS_BLOCK_HEIGHT + (NUM_PHYSICAL_BLOCKS - 1) * PHYS_BLOCK_SPACING
    top_y = center_y + total_h / 2.0 - PHYS_BLOCK_HEIGHT / 2.0
    return top_y - idx * (PHYS_BLOCK_HEIGHT + PHYS_BLOCK_SPACING)


def get_logic_x(idx: int) -> float:
    """Calculates x-coordinate for horizontal logical block idx (0 to 3)."""
    total_w = NUM_LOGICAL_BLOCKS * LOGIC_BLOCK_WIDTH + (NUM_LOGICAL_BLOCKS - 1) * LOGIC_BLOCK_SPACING
    start_x = LEFT_COL_X - total_w / 2.0 + LOGIC_BLOCK_WIDTH / 2.0
    return start_x + idx * (LOGIC_BLOCK_WIDTH + LOGIC_BLOCK_SPACING)


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class PagedAttentionMapping(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # PHASE 1 — LOGICAL CACHE
        # ----------------------------------------------------------------------
        logical_title = Text("Logical KV cache", font=FONT_MONO, font_size=FONT_SIZE_HEADER, color=COLOR_TEXT_PRIMARY)
        logical_title.move_to([LEFT_COL_X, 2.30, 0.0])

        logic_row_y = 0.50

        # Horizontal row of 4 cyan-outlined rectangular blocks: [A0] [A1] [A2] [A3]
        logical_blocks = []
        logical_ghost_slots = []
        for i in range(NUM_LOGICAL_BLOCKS):
            x_pos = get_logic_x(i)
            # Persistent ghost slot outline
            ghost = RoundedRectangle(
                corner_radius=LOGIC_CORNER_RADIUS,
                width=LOGIC_BLOCK_WIDTH,
                height=LOGIC_BLOCK_HEIGHT,
                fill_color=COLOR_PANEL,
                fill_opacity=0.35,
                stroke_color=COLOR_BORDER,
                stroke_width=1.2,
            ).move_to([x_pos, logic_row_y, 0.0])
            logical_ghost_slots.append(ghost)

            # Active cyan block
            b = create_block(
                label_text=f"A{i}",
                width=LOGIC_BLOCK_WIDTH,
                height=LOGIC_BLOCK_HEIGHT,
                corner_radius=LOGIC_CORNER_RADIUS,
                fill_color=COLOR_PANEL,
                stroke_color=COLOR_CYAN,
                text_color=COLOR_CYAN,
                stroke_width=1.8,
            )
            b.move_to([x_pos, logic_row_y, 0.0])
            logical_blocks.append(b)

        logical_subtext = Text(
            "Sequential view of Request A",
            font=FONT_SANS,
            font_size=FONT_SIZE_SUBTEXT,
            color=COLOR_TEXT_SECONDARY,
        )
        logical_subtext.move_to([LEFT_COL_X, -0.30, 0.0])

        self.play(
            FadeIn(logical_title, shift=UP * 0.15),
            LaggedStart(
                *[
                    AnimationGroup(FadeIn(logical_ghost_slots[i]), FadeIn(logical_blocks[i], shift=UP * 0.12))
                    for i in range(NUM_LOGICAL_BLOCKS)
                ],
                lag_ratio=0.15,
            ),
            FadeIn(logical_subtext, shift=UP * 0.10),
            run_time=DUR_PHASE1,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 2 — INTRODUCE PHYSICAL MEMORY
        # ----------------------------------------------------------------------
        physical_title = Text("Physical GPU memory", font=FONT_MONO, font_size=FONT_SIZE_HEADER, color=COLOR_TEXT_PRIMARY)
        physical_title.move_to([RIGHT_COL_X, 2.30, 0.0])

        # 8 Fixed-size physical blocks with dark neutral outlines: P0 to P7
        physical_slots = []
        for j in range(NUM_PHYSICAL_BLOCKS):
            y_pos = get_phys_y(j)
            p_block = create_block(
                label_text=f"P{j}",
                width=PHYS_BLOCK_WIDTH,
                height=PHYS_BLOCK_HEIGHT,
                corner_radius=PHYS_CORNER_RADIUS,
                fill_color=COLOR_PANEL,
                stroke_color=COLOR_BORDER,
                text_color=COLOR_TEXT_SECONDARY,
                stroke_width=1.4,
            )
            p_block.move_to([RIGHT_COL_X, y_pos, 0.0])
            physical_slots.append(p_block)

        self.play(
            FadeIn(physical_title, shift=UP * 0.15),
            LaggedStart(*[FadeIn(p, shift=LEFT * 0.10) for p in physical_slots], lag_ratio=0.08),
            run_time=DUR_PHASE2,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 3 — SCATTER THE BLOCKS
        # Animate: A0 -> P3, A1 -> P7, A2 -> P1, A3 -> P5
        # ----------------------------------------------------------------------
        target_positions = {
            i: [RIGHT_COL_X, get_phys_y(MAPPING[i]), 0.0]
            for i in range(NUM_LOGICAL_BLOCKS)
        }

        # Destination blocks styled as occupied cyan physical blocks
        occupied_phys_blocks = {}
        scatter_animations = []
        for i in range(NUM_LOGICAL_BLOCKS):
            target_p = MAPPING[i]
            target_pos = target_positions[i]
            
            dest_block = create_block(
                label_text=f"A{i}",
                width=PHYS_BLOCK_WIDTH,
                height=PHYS_BLOCK_HEIGHT,
                corner_radius=PHYS_CORNER_RADIUS,
                fill_color="#103B4D",
                stroke_color=COLOR_CYAN,
                text_color=COLOR_CYAN,
                stroke_width=2.0,
            )
            dest_block.move_to(target_pos)
            occupied_phys_blocks[target_p] = dest_block

            # Curved visual travel path
            arc_angle = -0.30 if (target_p % 2 == 0) else 0.30
            scatter_animations.append(
                MoveAlongPath(
                    logical_blocks[i],
                    ArcBetweenPoints(
                        logical_blocks[i].get_center(),
                        target_pos,
                        angle=arc_angle,
                    ),
                    rate_func=smooth,
                )
            )

        self.play(
            LaggedStart(*scatter_animations, lag_ratio=0.20),
            run_time=DUR_SCATTER,
        )

        # Replace physical slot placeholders with active occupied cyan blocks
        swap_anims = []
        for i in range(NUM_LOGICAL_BLOCKS):
            p_idx = MAPPING[i]
            swap_anims.append(FadeOut(physical_slots[p_idx]))
            swap_anims.append(FadeOut(logical_blocks[i]))
            swap_anims.append(FadeIn(occupied_phys_blocks[p_idx]))

        self.play(*swap_anims, run_time=0.4)
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 4 — CREATE THE MAPPING TABLE
        # Block Table:
        # Logical   Physical
        # 0         3
        # 1         7
        # 2         1
        # 3         5
        # ----------------------------------------------------------------------
        table_width = 3.30
        table_height = 3.40
        table_box = RoundedRectangle(
            corner_radius=0.12,
            width=table_width,
            height=table_height,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_BORDER,
            stroke_width=1.6,
        )
        table_box.move_to([CENTER_COL_X, -0.15, 0.0])

        table_title = Text("Block Table", font=FONT_MONO, font_size=18, color=COLOR_TEXT_PRIMARY)
        table_title.next_to(table_box.get_top(), DOWN, buff=0.22)

        table_divider = Line(
            start=[table_box.get_left()[0] + 0.25, table_title.get_bottom()[1] - 0.12, 0.0],
            end=[table_box.get_right()[0] - 0.25, table_title.get_bottom()[1] - 0.12, 0.0],
            stroke_color=COLOR_BORDER,
            stroke_width=1.2,
        )

        # Columns header
        col_hdr_l = Text("Logical", font=FONT_MONO, font_size=FONT_SIZE_TABLE, color=COLOR_TEXT_PRIMARY)
        col_hdr_p = Text("Physical", font=FONT_MONO, font_size=FONT_SIZE_TABLE, color=COLOR_CYAN)
        col_hdr_l.move_to([CENTER_COL_X - 0.75, table_title.get_bottom()[1] - 0.38, 0.0])
        col_hdr_p.move_to([CENTER_COL_X + 0.75, table_title.get_bottom()[1] - 0.38, 0.0])

        # Table rows
        row_entries = []
        table_start_y = col_hdr_l.get_bottom()[1] - 0.32
        for r_idx in range(4):
            y_r = table_start_y - r_idx * 0.42
            val_l = Text(str(r_idx), font=FONT_MONO, font_size=FONT_SIZE_TABLE, color=COLOR_TEXT_PRIMARY)
            val_p = Text(str(MAPPING[r_idx]), font=FONT_MONO, font_size=FONT_SIZE_TABLE, color=COLOR_CYAN)
            val_l.move_to([CENTER_COL_X - 0.75, y_r, 0.0])
            val_p.move_to([CENTER_COL_X + 0.75, y_r, 0.0])
            row_entries.extend([val_l, val_p])

        table_group = VGroup(
            table_box,
            table_title,
            table_divider,
            col_hdr_l,
            col_hdr_p,
            *row_entries,
        )

        # Connection visual: subtle guide arrows from table to physical locations
        guide_lines = []
        for r_idx in range(4):
            p_idx = MAPPING[r_idx]
            p_target = occupied_phys_blocks[p_idx].get_left()
            tbl_source = np.array([CENTER_COL_X + 1.15, table_start_y - r_idx * 0.42, 0.0])
            arrow = Arrow(
                start=tbl_source,
                end=p_target,
                buff=0.08,
                color=COLOR_CYAN,
                stroke_width=1.4,
                tip_length=0.14,
                stroke_opacity=0.55,
            )
            guide_lines.append(arrow)

        self.play(
            FadeIn(table_box, shift=UP * 0.15),
            FadeIn(table_title),
            Create(table_divider),
            FadeIn(col_hdr_l),
            FadeIn(col_hdr_p),
            LaggedStart(*[FadeIn(entry, shift=RIGHT * 0.08) for entry in row_entries], lag_ratio=0.10),
            run_time=DUR_TABLE_INTRO,
        )
        self.play(
            LaggedStart(*[FadeIn(line) for line in guide_lines], lag_ratio=0.12),
            run_time=0.8,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 5 — ATTENTION READ
        # Access in logical order: A0 (P3) -> A1 (P7) -> A2 (P1) -> A3 (P5)
        # ----------------------------------------------------------------------
        attention_label = Text("Attention", font=FONT_MONO, font_size=17, color=COLOR_AMBER)
        attention_label.move_to([RIGHT_COL_X, 2.75, 0.0])

        self.play(
            FadeIn(attention_label, shift=DOWN * 0.10),
            *[FadeOut(line) for line in guide_lines],
            run_time=0.6,
        )

        # Highlight sequence: A0 -> A1 -> A2 -> A3
        read_order = [0, 1, 2, 3]
        for step, log_idx in enumerate(read_order):
            phys_idx = MAPPING[log_idx]
            target_block = occupied_phys_blocks[phys_idx]

            # Amber highlight pulse indicator
            highlight_box = RoundedRectangle(
                corner_radius=PHYS_CORNER_RADIUS + 0.02,
                width=PHYS_BLOCK_WIDTH + 0.14,
                height=PHYS_BLOCK_HEIGHT + 0.14,
                fill_color=COLOR_AMBER,
                fill_opacity=0.22,
                stroke_color=COLOR_AMBER,
                stroke_width=2.5,
            ).move_to(target_block.get_center())

            read_tag = Text(f"read: A{log_idx}", font=FONT_MONO, font_size=13, color=COLOR_AMBER)
            read_tag.next_to(highlight_box, RIGHT, buff=0.15)

            # Table row highlight
            row_l = row_entries[log_idx * 2]
            row_p = row_entries[log_idx * 2 + 1]

            self.play(
                Create(highlight_box),
                FadeIn(read_tag, shift=RIGHT * 0.10),
                row_l.animate.set_color(COLOR_AMBER),
                row_p.animate.set_color(COLOR_AMBER),
                run_time=0.45,
            )
            self.wait(0.38)
            self.play(
                FadeOut(highlight_box),
                FadeOut(read_tag),
                row_l.animate.set_color(COLOR_TEXT_PRIMARY),
                row_p.animate.set_color(COLOR_CYAN),
                run_time=0.30,
            )

        self.play(FadeOut(attention_label), run_time=0.4)
        self.wait(0.3)

        # ----------------------------------------------------------------------
        # PHASE 6 — FINAL INSIGHT
        # "Logical continuity does not require physical contiguity."
        # ----------------------------------------------------------------------
        # Shift visual elements slightly upward to create generous bottom space
        up_shift = UP * 0.55
        all_scene_elements = VGroup(
            logical_title,
            logical_subtext,
            *logical_ghost_slots,
            table_group,
            physical_title,
            *[physical_slots[j] for j in range(NUM_PHYSICAL_BLOCKS) if j not in occupied_phys_blocks],
            *[occupied_phys_blocks[k] for k in occupied_phys_blocks],
        )

        self.play(
            all_scene_elements.animate.shift(up_shift),
            run_time=DUR_FINAL_MOVE,
            rate_func=smooth,
        )

        # Build final statement:
        # "Logical continuity does not require physical contiguity."
        text_part1 = Text("Logical continuity", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_TEXT_PRIMARY)
        text_part2 = Text(" does not require ", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_TEXT_PRIMARY)
        text_part3 = Text("physical contiguity.", font=FONT_SANS, font_size=FONT_SIZE_FINAL, color=COLOR_CYAN)

        final_statement = VGroup(text_part1, text_part2, text_part3).arrange(RIGHT, buff=0.08)
        final_statement.move_to([0.0, -3.10, 0.0])

        # Subtle amber underline placed cleanly beneath "Logical continuity"
        underline = Line(
            start=[text_part1.get_left()[0], text_part1.get_bottom()[1] - 0.14, 0.0],
            end=[text_part1.get_right()[0], text_part1.get_bottom()[1] - 0.14, 0.0],
            stroke_color=COLOR_AMBER,
            stroke_width=2.5,
        )

        self.play(
            FadeIn(final_statement, shift=UP * 0.15),
            Create(underline),
            run_time=DUR_FINAL_STATEMENT,
        )

        # Hold final stable frame for at least 3 seconds
        self.wait(DUR_FINAL_HOLD)
