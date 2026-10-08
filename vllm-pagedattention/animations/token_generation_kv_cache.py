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
COLOR_CYAN = "#22D3EE"            # Generated tokens & KV cache accent
COLOR_TEAL = "#2DD4BF"            # Accent teal
COLOR_CORAL = "#FB7185"           # Accent coral
COLOR_AMBER = "#F59E0B"           # Directional arrow accent

# Typography
FONT_MONO = "Courier New"         # Monospaced font for tokens & systems labels
FONT_SANS = "Arial"               # Clean sans-serif font for descriptive text
FONT_SIZE_TITLE = 22              # Section titles ("Prompt", "KV CACHE")
FONT_SIZE_TOKEN = 19              # Text within token blocks
FONT_SIZE_LABEL = 15              # Dynamic action labels ("predict next token")
FONT_SIZE_EMPHASIS = 26           # Final takeaway sentence

# Content Tokens
PROMPT_WORDS = ["The", "capital", "of", "France"]
GENERATED_WORDS = ["Paris", "is", "beautiful", "today"]

# Token Block Dimensions
TOKEN_HEIGHT = 0.65
TOKEN_CORNER_RADIUS = 0.08
TOKEN_H_PADDING = 0.36
TOKEN_SPACING = 0.14

# KV Cache Panel Dimensions
CACHE_WIDTH = 4.60
CACHE_HEIGHT = 4.30
CACHE_CORNER_RADIUS = 0.14
CACHE_STROKE_WIDTH = 1.80

# Cache Memory Blocks
CACHE_BLOCK_WIDTH = 3.80
CACHE_BLOCK_HEIGHT = 0.36
CACHE_BLOCK_CORNER_RADIUS = 0.06
CACHE_BLOCK_SPACING = 0.08

# Animation Durations (seconds)
DUR_PHASE1 = 1.2
DUR_ARROW = 0.8
DUR_TOKEN_STEP = 0.85
DUR_WAIT_SHORT = 0.35
DUR_PHASE4_MOVE = 1.2
DUR_STACK_GROWTH = 1.0
DUR_FINAL_SENTENCE = 0.9
DUR_FINAL_HOLD = 2.5


# ==============================================================================
# HELPER FUNCTIONS
# ==============================================================================
def create_token_block(
    word: str,
    bg_color: str = COLOR_PANEL,
    border_color: str = COLOR_BORDER,
    text_color: str = COLOR_TEXT_PRIMARY,
    stroke_width: float = 1.5,
    font_size: int = FONT_SIZE_TOKEN,
    height: float = TOKEN_HEIGHT,
) -> VGroup:
    """Creates a rectangular token block with monospaced text."""
    label = Text(word, font=FONT_MONO, font_size=font_size, color=text_color)
    box_width = max(0.85, label.width + TOKEN_H_PADDING)
    box = RoundedRectangle(
        corner_radius=TOKEN_CORNER_RADIUS,
        width=box_width,
        height=height,
        fill_color=bg_color,
        fill_opacity=1.0,
        stroke_color=border_color,
        stroke_width=stroke_width,
    )
    return VGroup(box, label)


def create_cache_block(
    width: float = CACHE_BLOCK_WIDTH,
    height: float = CACHE_BLOCK_HEIGHT,
    color: str = COLOR_CYAN,
    opacity: float = 0.90,
) -> VGroup:
    """Creates an abstract memory block representing cached KV states."""
    rect = RoundedRectangle(
        corner_radius=CACHE_BLOCK_CORNER_RADIUS,
        width=width,
        height=height,
        fill_color=color,
        fill_opacity=opacity,
        stroke_color=color,
        stroke_width=1.5,
    )
    # Subtle inner divider line to visually signify abstract structured memory
    divider = Line(
        start=rect.get_top(),
        end=rect.get_bottom(),
        stroke_color=COLOR_BG,
        stroke_width=1.2,
        stroke_opacity=0.45,
    )
    return VGroup(rect, divider)


def build_final_sentence() -> VGroup:
    """Builds the exact sentence: 'More generated tokens → larger KV cache'."""
    part1 = Text("More generated tokens ", font=FONT_SANS, font_size=FONT_SIZE_EMPHASIS, color=COLOR_TEXT_PRIMARY)
    part2 = Text("→", font=FONT_SANS, font_size=FONT_SIZE_EMPHASIS + 2, color=COLOR_AMBER)
    part3 = Text(" larger ", font=FONT_SANS, font_size=FONT_SIZE_EMPHASIS, color=COLOR_TEXT_PRIMARY)
    part4 = Text("KV cache", font=FONT_SANS, font_size=FONT_SIZE_EMPHASIS, color=COLOR_CYAN)
    
    sentence = VGroup(part1, part2, part3, part4).arrange(RIGHT, buff=0.12)
    return sentence


# ==============================================================================
# MAIN SCENE
# ==============================================================================
class TokenGenerationKVCache(Scene):
    def construct(self):
        # ----------------------------------------------------------------------
        # PHASE 1 — PROMPT & EMPTY KV CACHE
        # ----------------------------------------------------------------------
        left_center_x = -3.40
        right_center_x = 3.40

        # Prompt section header
        prompt_title = Text(
            "Prompt",
            font=FONT_MONO,
            font_size=FONT_SIZE_TITLE,
            color=COLOR_TEXT_SECONDARY,
        )
        prompt_title.move_to([left_center_x, 1.85, 0])

        # Prompt tokens: "The" "capital" "of" "France"
        prompt_blocks = [
            create_token_block(
                word=w,
                bg_color=COLOR_PANEL,
                border_color=COLOR_BORDER,
                text_color=COLOR_TEXT_PRIMARY,
                stroke_width=1.5,
            )
            for w in PROMPT_WORDS
        ]
        prompt_tokens_row = VGroup(*prompt_blocks).arrange(RIGHT, buff=TOKEN_SPACING)
        prompt_tokens_row.move_to([left_center_x, 1.15, 0])
        prompt_group = VGroup(prompt_title, prompt_tokens_row)

        # KV Cache container panel on the right
        cache_panel = RoundedRectangle(
            corner_radius=CACHE_CORNER_RADIUS,
            width=CACHE_WIDTH,
            height=CACHE_HEIGHT,
            fill_color=COLOR_PANEL,
            fill_opacity=0.65,
            stroke_color=COLOR_BORDER,
            stroke_width=CACHE_STROKE_WIDTH,
        )
        cache_panel.move_to([right_center_x, -0.25, 0])

        cache_title = Text(
            "KV CACHE",
            font=FONT_MONO,
            font_size=FONT_SIZE_TITLE,
            color=COLOR_TEXT_PRIMARY,
        )
        cache_title.next_to(cache_panel.get_top(), DOWN, buff=0.25)

        cache_divider = Line(
            start=[cache_panel.get_left()[0] + 0.35, cache_title.get_bottom()[1] - 0.12, 0],
            end=[cache_panel.get_right()[0] - 0.35, cache_title.get_bottom()[1] - 0.12, 0],
            stroke_color=COLOR_BORDER,
            stroke_width=1.2,
        )
        cache_panel_group = VGroup(cache_panel, cache_title, cache_divider)

        # Display initial prompt and empty cache panel
        self.play(
            FadeIn(prompt_title, shift=UP * 0.15),
            LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in prompt_blocks], lag_ratio=0.12),
            Create(cache_panel),
            FadeIn(cache_title),
            Create(cache_divider),
            run_time=DUR_PHASE1,
        )
        self.wait(DUR_WAIT_SHORT)

        # ----------------------------------------------------------------------
        # PHASE 2 — FIRST TOKEN ("Paris")
        # ----------------------------------------------------------------------
        # Animate cyan arrow toward "predict next token" label
        predict_label = Text(
            "predict next token",
            font=FONT_MONO,
            font_size=FONT_SIZE_LABEL,
            color=COLOR_CYAN,
        )
        predict_label.move_to([left_center_x, 0.22, 0])

        predict_arrow = Arrow(
            start=[left_center_x, 0.72, 0],
            end=[left_center_x, 0.44, 0],
            color=COLOR_CYAN,
            stroke_width=2.2,
            tip_length=0.16,
            buff=0.0,
        )

        self.play(
            GrowArrow(predict_arrow),
            FadeIn(predict_label, shift=DOWN * 0.1),
            run_time=DUR_ARROW,
        )

        # Precompute positions for the 4 generated tokens row
        gen_blocks = [
            create_token_block(
                word=w,
                bg_color=COLOR_PANEL,
                border_color=COLOR_CYAN,
                text_color=COLOR_CYAN,
                stroke_width=1.8,
            )
            for w in GENERATED_WORDS
        ]
        gen_tokens_row = VGroup(*gen_blocks).arrange(RIGHT, buff=TOKEN_SPACING)
        gen_tokens_row.move_to([left_center_x, -0.65, 0])

        # Precompute stacked positions for cyan cache blocks inside the panel
        stack_baseline_y = cache_panel.get_bottom()[1] + 0.32
        cache_blocks = []
        for i in range(len(GENERATED_WORDS)):
            block_y = stack_baseline_y + i * (CACHE_BLOCK_HEIGHT + CACHE_BLOCK_SPACING)
            b = create_cache_block()
            b.move_to([right_center_x, block_y, 0])
            cache_blocks.append(b)

        # Reveal first token "Paris" and add first cyan block to KV CACHE
        self.play(
            FadeIn(gen_blocks[0], shift=UP * 0.15),
            FadeIn(cache_blocks[0], shift=UP * 0.15),
            run_time=DUR_TOKEN_STEP,
        )
        self.wait(DUR_WAIT_SHORT)

        # ----------------------------------------------------------------------
        # PHASE 3 — MORE TOKENS ("is", "beautiful", "today")
        # ----------------------------------------------------------------------
        for idx in range(1, len(GENERATED_WORDS)):
            self.play(
                FadeIn(gen_blocks[idx], shift=UP * 0.15),
                FadeIn(cache_blocks[idx], shift=UP * 0.15),
                run_time=DUR_TOKEN_STEP,
            )
            self.wait(DUR_WAIT_SHORT)

        self.wait(0.3)

        # ----------------------------------------------------------------------
        # PHASE 4 — FINAL EMPHASIS
        # ----------------------------------------------------------------------
        # Fade out transitional prediction indicator
        self.play(
            FadeOut(predict_arrow),
            FadeOut(predict_label),
            run_time=0.4,
        )

        # Unified group of active cache elements (panel + 4 initial blocks)
        initial_cache_elements = VGroup(cache_panel_group, *cache_blocks)

        # Move prompt and generated tokens slightly upward into unified top sequence
        # Center the KV cache panel and its blocks
        target_cache_center = np.array([0.0, -0.75, 0.0])
        cache_shift_vector = target_cache_center - cache_panel.get_center()

        self.play(
            prompt_group.animate.move_to([-2.40, 2.75, 0.0]),
            gen_tokens_row.animate.move_to([2.40, 2.75, 0.0]),
            initial_cache_elements.animate.shift(cache_shift_vector),
            run_time=DUR_PHASE4_MOVE,
            rate_func=smooth,
        )

        # Inside centered panel, show growing stack of cyan blocks
        extra_cache_blocks = []
        centered_baseline_y = (
            target_cache_center[1] - CACHE_HEIGHT / 2.0 + 0.32
        )
        for j in range(len(GENERATED_WORDS), len(GENERATED_WORDS) + 3):
            extra_y = centered_baseline_y + j * (
                CACHE_BLOCK_HEIGHT + CACHE_BLOCK_SPACING
            )
            eb = create_cache_block()
            eb.move_to([0.0, extra_y, 0.0])
            extra_cache_blocks.append(eb)

        self.play(
            LaggedStart(
                *[FadeIn(eb, shift=UP * 0.12) for eb in extra_cache_blocks],
                lag_ratio=0.25,
            ),
            run_time=DUR_STACK_GROWTH,
            rate_func=smooth,
        )

        # Reveal exact emphasis sentence below the centered cache panel
        final_sentence = build_final_sentence()
        final_sentence.move_to([0.0, -3.35, 0.0])

        self.play(
            FadeIn(final_sentence, shift=UP * 0.18),
            run_time=DUR_FINAL_SENTENCE,
        )

        # Hold the final stable composition for at least 2 seconds
        self.wait(DUR_FINAL_HOLD)
