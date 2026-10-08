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
COLOR_CYAN = "#22D3EE"            # Active paged blocks, accents
COLOR_TEAL = "#2DD4BF"            # Paged summary & efficiency highlights
COLOR_CORAL = "#FB7185"           # Old model, over-allocation & waste
COLOR_AMBER = "#F59E0B"           # Allocation triggers & dynamic indicators

# Typography
FONT_SANS = "Segoe UI"
FONT_MONO = "Consolas"
FONT_SIZE_TITLE = 23
FONT_SIZE_SUBTITLE = 14
FONT_SIZE_HEADER = 16
FONT_SIZE_BLOCK = 13
FONT_SIZE_STAT = 16
FONT_SIZE_STMT1 = 24
FONT_SIZE_STMT2 = 19

# Durations (seconds)
DUR_OLD_INTRO = 0.8
DUR_OLD_BLOCKS = 0.9
DUR_OLD_FADE = 1.0
DUR_PAGED_INTRO = 1.0
DUR_INITIAL_ALLOC = 0.8
DUR_TOKEN_STEP = 0.55
DUR_NEW_ALLOC = 0.75
DUR_STAT_INTRO = 0.9
DUR_FINAL_STMT1 = 0.85
DUR_FINAL_STMT2 = 0.85
DUR_FINAL_HOLD = 2.8


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class DynamicKVAllocation(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # Geometry & Layout Coordinates
        # ----------------------------------------------------------------------
        left_center_x = -3.55
        right_center_x = 3.55
        panel_y = 1.25
        panel_w = 6.20
        panel_h = 4.00

        # ----------------------------------------------------------------------
        # PHASE 1 — OLD MODEL (Left Panel)
        # ----------------------------------------------------------------------
        old_panel = RoundedRectangle(
            corner_radius=0.14,
            width=panel_w,
            height=panel_h,
            fill_color=COLOR_PANEL,
            fill_opacity=0.75,
            stroke_color=COLOR_BORDER,
            stroke_width=1.4,
        ).move_to([left_center_x, panel_y, 0])

        old_title = Text("OLD", font=FONT_SANS, font_size=FONT_SIZE_TITLE, color=COLOR_CORAL)
        old_title.move_to([left_center_x, panel_y + 1.52, 0])

        old_subtitle = Text(
            "Reserve maximum length",
            font=FONT_SANS,
            font_size=FONT_SIZE_SUBTITLE,
            color=COLOR_SECONDARY,
        ).next_to(old_title, DOWN, buff=0.14)

        old_req_label = Text("Request A", font=FONT_SANS, font_size=FONT_SIZE_HEADER, color=COLOR_CORAL)
        old_req_label.move_to([left_center_x, panel_y + 0.60, 0])

        # 8 Horizontal blocks pre-allocated contiguous buffer
        num_old_blocks = 8
        b_w = 0.58
        b_h = 0.82
        b_spacing = 0.08
        total_old_w = num_old_blocks * b_w + (num_old_blocks - 1) * b_spacing
        start_old_x = left_center_x - total_old_w / 2.0 + b_w / 2.0
        old_blocks_y = panel_y - 0.12

        old_blocks = []
        old_block_labels = []
        for i in range(num_old_blocks):
            bx = start_old_x + i * (b_w + b_spacing)
            rect = RoundedRectangle(
                corner_radius=0.08,
                width=b_w,
                height=b_h,
                fill_color="#381520",
                fill_opacity=0.90,
                stroke_color=COLOR_CORAL,
                stroke_width=1.8,
            ).move_to([bx, old_blocks_y, 0])
            lbl = Text(f"B{i}", font=FONT_MONO, font_size=FONT_SIZE_BLOCK, color=COLOR_CORAL)
            lbl.move_to(rect.get_center())
            old_blocks.append(rect)
            old_block_labels.append(lbl)

        # Animate Phase 1 Intro
        self.play(
            FadeIn(old_panel, shift=UP * 0.15),
            FadeIn(old_title, shift=UP * 0.10),
            FadeIn(old_subtitle, shift=UP * 0.10),
            run_time=DUR_OLD_INTRO,
        )
        self.play(
            FadeIn(old_req_label, shift=DOWN * 0.10),
            LaggedStart(*[FadeIn(old_blocks[i]) for i in range(8)], lag_ratio=0.05),
            LaggedStart(*[FadeIn(old_block_labels[i]) for i in range(8)], lag_ratio=0.05),
            run_time=DUR_OLD_BLOCKS,
        )
        self.wait(0.4)

        # Fade 5 blocks to muted coral / transparent and label "unused"
        fade_anims = []
        for i in range(3, 8):
            fade_anims.append(
                old_blocks[i].animate.set_fill(color=COLOR_PANEL, opacity=0.35).set_stroke(color="#4A222B", width=1.2)
            )
            fade_anims.append(
                old_block_labels[i].animate.set_color("#6B3542")
            )

        used_line = Line(
            start=[old_blocks[0].get_left()[0], old_blocks_y - 0.58, 0],
            end=[old_blocks[2].get_right()[0], old_blocks_y - 0.58, 0],
            stroke_color=COLOR_TEXT_WHITE,
            stroke_width=1.5,
        )
        used_label = Text("used (3)", font=FONT_SANS, font_size=12, color=COLOR_SECONDARY).next_to(
            used_line, DOWN, buff=0.10
        )
        used_group = VGroup(used_line, used_label)

        unused_line = Line(
            start=[old_blocks[3].get_left()[0], old_blocks_y - 0.58, 0],
            end=[old_blocks[7].get_right()[0], old_blocks_y - 0.58, 0],
            stroke_color=COLOR_CORAL,
            stroke_width=1.5,
        )
        unused_label = Text("unused", font=FONT_SANS, font_size=12, color=COLOR_CORAL).next_to(
            unused_line, DOWN, buff=0.10
        )
        unused_group = VGroup(unused_line, unused_label)

        self.play(
            *fade_anims,
            FadeIn(used_group, shift=UP * 0.10),
            FadeIn(unused_group, shift=UP * 0.10),
            run_time=DUR_OLD_FADE,
        )
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 2 — NEW MODEL (Right Panel)
        # ----------------------------------------------------------------------
        new_panel = RoundedRectangle(
            corner_radius=0.14,
            width=panel_w,
            height=panel_h,
            fill_color=COLOR_PANEL,
            fill_opacity=0.75,
            stroke_color=COLOR_BORDER,
            stroke_width=1.4,
        ).move_to([right_center_x, panel_y, 0])

        new_title = Text("PAGED", font=FONT_SANS, font_size=FONT_SIZE_TITLE, color=COLOR_CYAN)
        new_title.move_to([right_center_x, panel_y + 1.52, 0])

        new_subtitle = Text(
            "Allocate blocks on demand",
            font=FONT_SANS,
            font_size=FONT_SIZE_SUBTITLE,
            color=COLOR_SECONDARY,
        ).next_to(new_title, DOWN, buff=0.14)

        # Header row inside right panel: Request A label & token counter
        row_header_y = panel_y + 0.60
        new_req_label = Text("Request A", font=FONT_SANS, font_size=FONT_SIZE_HEADER, color=COLOR_CYAN)
        new_req_label.move_to([right_center_x - 1.45, row_header_y, 0])

        counter_bg = RoundedRectangle(
            corner_radius=0.06,
            width=1.85,
            height=0.38,
            fill_color=COLOR_PANEL,
            fill_opacity=0.95,
            stroke_color=COLOR_BORDER,
            stroke_width=1.2,
        ).move_to([right_center_x + 1.35, row_header_y, 0])

        counter_text = Text("tokens: 1", font=FONT_MONO, font_size=13, color=COLOR_TEXT_WHITE)
        counter_text.move_to(counter_bg.get_center())
        counter_group = VGroup(counter_bg, counter_text)

        # 3x4 Grid of GPU Physical Memory (12 fixed-size blocks)
        grid_rows = 3
        grid_cols = 4
        gw = 1.15
        gh = 0.44
        g_hgap = 0.16
        g_vgap = 0.14

        total_gw = grid_cols * gw + (grid_cols - 1) * g_hgap
        total_gh = grid_rows * gh + (grid_rows - 1) * g_vgap
        grid_start_x = right_center_x - total_gw / 2.0 + gw / 2.0
        grid_center_y = panel_y - 0.50
        grid_start_y = grid_center_y + total_gh / 2.0 - gh / 2.0

        grid_rects = []
        grid_labels = []
        for r in range(grid_rows):
            for c in range(grid_cols):
                slot_idx = r * grid_cols + c
                cx = grid_start_x + c * (gw + g_hgap)
                cy = grid_start_y - r * (gh + g_vgap)
                rect = RoundedRectangle(
                    corner_radius=0.06,
                    width=gw,
                    height=gh,
                    fill_color="#121A2B",
                    fill_opacity=0.5,
                    stroke_color=COLOR_BORDER,
                    stroke_width=1.2,
                ).move_to([cx, cy, 0])
                lbl = Text(f"P{slot_idx}", font=FONT_MONO, font_size=11, color=COLOR_SECONDARY).set_opacity(0.5)
                lbl.move_to(rect.get_center())
                grid_rects.append(rect)
                grid_labels.append(lbl)

        grid_all = VGroup(*grid_rects, *grid_labels)

        self.play(
            FadeIn(new_panel, shift=UP * 0.15),
            FadeIn(new_title, shift=UP * 0.10),
            FadeIn(new_subtitle, shift=UP * 0.10),
            FadeIn(new_req_label),
            FadeIn(counter_group),
            FadeIn(grid_all),
            run_time=DUR_PAGED_INTRO,
        )
        self.wait(0.3)

        # Show 2 physical blocks allocated to Request A initially (cyan)
        # Non-contiguous slots: Slot 1 (row 0, col 1) and Slot 6 (row 1, col 2)
        initial_slots = [1, 6]
        req_blocks = {}
        alloc_anims = []
        for idx, slot_num in enumerate(initial_slots):
            c_rect = RoundedRectangle(
                corner_radius=0.06,
                width=gw,
                height=gh,
                fill_color="#0E3545",
                fill_opacity=0.95,
                stroke_color=COLOR_CYAN,
                stroke_width=2.0,
            ).move_to(grid_rects[slot_num].get_center())
            c_lbl = Text(f"A{idx}", font=FONT_MONO, font_size=13, color=COLOR_CYAN)
            c_lbl.move_to(c_rect.get_center())
            req_blocks[idx] = VGroup(c_rect, c_lbl)
            alloc_anims.append(
                AnimationGroup(
                    FadeOut(grid_labels[slot_num]),
                    FadeIn(req_blocks[idx], scale=1.08),
                )
            )

        self.play(*alloc_anims, run_time=DUR_INITIAL_ALLOC)
        self.wait(0.4)

        # ----------------------------------------------------------------------
        # PHASE 3 — GROWING SEQUENCE
        # Tokens: 1 -> 4 -> 8 -> 12 -> 16
        # ----------------------------------------------------------------------
        # Step 3a: Grow to 4 tokens
        c4 = Text("tokens: 4", font=FONT_MONO, font_size=13, color=COLOR_TEXT_WHITE).move_to(counter_bg.get_center())
        self.play(
            Transform(counter_text, c4),
            req_blocks[0][0].animate.set_stroke(color=COLOR_CYAN, width=2.4),
            run_time=DUR_TOKEN_STEP,
        )
        self.wait(0.3)

        # Step 3b: Grow to 8 tokens (fills 2nd block)
        c8 = Text("tokens: 8", font=FONT_MONO, font_size=13, color=COLOR_TEXT_WHITE).move_to(counter_bg.get_center())
        self.play(
            Transform(counter_text, c8),
            req_blocks[1][0].animate.set_stroke(color=COLOR_CYAN, width=2.4),
            run_time=DUR_TOKEN_STEP,
        )
        self.wait(0.3)

        # Helper for allocating a new physical block on demand
        def allocate_new_block(blk_id, target_slot, tok_count):
            c_new = Text(f"tokens: {tok_count}", font=FONT_MONO, font_size=13, color=COLOR_TEXT_WHITE).move_to(
                counter_bg.get_center()
            )
            c_rect = RoundedRectangle(
                corner_radius=0.06,
                width=gw,
                height=gh,
                fill_color="#0E3545",
                fill_opacity=0.95,
                stroke_color=COLOR_CYAN,
                stroke_width=2.0,
            ).move_to(grid_rects[target_slot].get_center())
            c_lbl = Text(f"A{blk_id}", font=FONT_MONO, font_size=13, color=COLOR_CYAN)
            c_lbl.move_to(c_rect.get_center())
            new_grp = VGroup(c_rect, c_lbl)
            req_blocks[blk_id] = new_grp

            # Dynamic connector arrow from previous block to new allocated block
            prev_block_center = req_blocks[blk_id - 1].get_center()
            alloc_arrow = Arrow(
                start=prev_block_center,
                end=c_rect.get_center(),
                buff=0.18,
                color=COLOR_AMBER,
                stroke_width=2.0,
                tip_length=0.14,
            )

            # Highlight pulse indicator
            flash_box = RoundedRectangle(
                corner_radius=0.08,
                width=gw + 0.12,
                height=gh + 0.12,
                stroke_color=COLOR_AMBER,
                stroke_width=2.2,
                fill_opacity=0.0,
            ).move_to(grid_rects[target_slot].get_center())

            alloc_tag = Text("+alloc block", font=FONT_SANS, font_size=11, color=COLOR_AMBER).next_to(
                flash_box, UP, buff=0.06
            )

            self.play(
                Transform(counter_text, c_new),
                FadeOut(grid_labels[target_slot]),
                Create(alloc_arrow),
                FadeIn(new_grp, scale=1.10),
                Create(flash_box),
                FadeIn(alloc_tag, shift=UP * 0.08),
                run_time=DUR_NEW_ALLOC,
            )
            self.play(
                FadeOut(alloc_arrow),
                FadeOut(flash_box),
                FadeOut(alloc_tag),
                run_time=0.35,
            )

        # Step 3c: Grow to 12 tokens -> allocate 3rd block (slot 8)
        allocate_new_block(blk_id=2, target_slot=8, tok_count=12)
        self.wait(0.3)

        # Step 3d: Grow to 16 tokens -> allocate 4th block (slot 11)
        allocate_new_block(blk_id=3, target_slot=11, tok_count=16)
        self.wait(0.5)

        # ----------------------------------------------------------------------
        # PHASE 4 — MEMORY COMPARISON
        # ----------------------------------------------------------------------
        stat_y = -1.25
        badge_w = 4.0
        badge_h = 0.54

        old_badge = RoundedRectangle(
            corner_radius=0.10,
            width=badge_w,
            height=badge_h,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_CORAL,
            stroke_width=1.4,
        ).move_to([left_center_x, stat_y, 0])
        old_stat = Text("8 blocks reserved", font=FONT_SANS, font_size=FONT_SIZE_STAT, color=COLOR_CORAL)
        old_stat.move_to(old_badge.get_center())
        old_stat_group = VGroup(old_badge, old_stat)

        new_badge = RoundedRectangle(
            corner_radius=0.10,
            width=badge_w,
            height=badge_h,
            fill_color=COLOR_PANEL,
            fill_opacity=0.90,
            stroke_color=COLOR_TEAL,
            stroke_width=1.4,
        ).move_to([right_center_x, stat_y, 0])
        new_stat = Text("4 blocks allocated", font=FONT_SANS, font_size=FONT_SIZE_STAT, color=COLOR_TEAL)
        new_stat.move_to(new_badge.get_center())
        new_stat_group = VGroup(new_badge, new_stat)

        self.play(
            FadeIn(old_stat_group, shift=UP * 0.12),
            FadeIn(new_stat_group, shift=UP * 0.12),
            run_time=DUR_STAT_INTRO,
        )
        self.wait(0.6)

        # ----------------------------------------------------------------------
        # PHASE 5 — FINAL STATEMENT
        # Display exactly:
        # "Allocate memory when you need it."
        # "More useful GPU memory → more requests fit"
        # ----------------------------------------------------------------------
        stmt1 = Text(
            "Allocate memory when you need it.",
            font=FONT_SANS,
            font_size=FONT_SIZE_STMT1,
            color=COLOR_TEXT_WHITE,
        ).move_to([0, -2.25, 0])

        p1 = Text("More ", font=FONT_SANS, font_size=FONT_SIZE_STMT2, color=COLOR_TEXT_WHITE)
        p2 = Text("useful GPU memory", font=FONT_SANS, font_size=FONT_SIZE_STMT2, color=COLOR_CYAN)
        p3 = Text(" → ", font=FONT_SANS, font_size=FONT_SIZE_STMT2, color=COLOR_TEXT_WHITE)
        p4 = Text("more requests fit", font=FONT_SANS, font_size=FONT_SIZE_STMT2, color=COLOR_TEAL)
        stmt2 = VGroup(p1, p2, p3, p4).arrange(RIGHT, buff=0.06).move_to([0, -2.85, 0])

        # Underline under statement 1
        stmt1_underline = Line(
            start=[stmt1.get_left()[0], stmt1.get_bottom()[1] - 0.12, 0],
            end=[stmt1.get_right()[0], stmt1.get_bottom()[1] - 0.12, 0],
            stroke_color=COLOR_AMBER,
            stroke_width=2.0,
        )

        self.play(
            FadeIn(stmt1, shift=UP * 0.12),
            Create(stmt1_underline),
            run_time=DUR_FINAL_STMT1,
        )
        self.play(
            FadeIn(stmt2, shift=UP * 0.10),
            run_time=DUR_FINAL_STMT2,
        )

        # Hold final frame stable for 2.8 seconds
        self.wait(DUR_FINAL_HOLD)
