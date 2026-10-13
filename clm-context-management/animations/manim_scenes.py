"""Context Atlas presentation animations (Manim Community Edition).

Slides are designed for a 16:9 frame. Suggested render command:
  manim -pqh context_atlas_scenes.py ScalingComparisonScene

For final render, use -r 1920,1080 and transparent_background=False.
Fonts: Inter and IBM Plex Mono are preferred; install locally if desired.
Color palette from the Context Atlas visual system.
"""
from manim import *

# ---------- Context Atlas palette ----------
BG = "#FAF7F2"
SURFACE = "#FFFFFF"
OCHRE = "#C49A6C"
SAND = "#E8DCCB"
INK = "#332F2B"
BLUE = "#426A8C"
BLUE_PALE = "#E5EDF4"
TEAL = "#397F78"
TEAL_PALE = "#DCECE8"
VIOLET = "#8973A8"
VIOLET_PALE = "#E5DDF0"
SAGE = "#64865B"
SAGE_PALE = "#E5EDDF"
CORAL = "#C15D4B"
CORAL_PALE = "#F4E1DC"
DARK = "#172B38"
DARK_TEXT = "#F9F7F2"
MUTED = "#756B62"

config.background_color = BG
config.frame_width = 14.222
config.frame_height = 8.0

# ---------- reusable helpers ----------
def label(text, size=24, color=INK, font="Segoe UI", **kwargs):
    return Text(text, font=font, font_size=size, color=color, **kwargs)


def mono(text, size=20, color=INK, **kwargs):
    return Text(text, font="Cascadia Mono", font_size=size, color=color, **kwargs)


def panel(title, body, width=3.3, height=1.0, fill=SURFACE, stroke=SAND,
          title_color=INK, body_color=INK, title_size=22, body_size=18, radius=0.12):
    rect = RoundedRectangle(corner_radius=radius, width=width, height=height,
                            stroke_color=stroke, stroke_width=1.5, fill_color=fill,
                            fill_opacity=1)
    t = label(title, title_size, title_color, weight="MEDIUM")
    b = label(body, body_size, body_color)
    group = VGroup(rect, t, b)
    t.move_to(rect.get_center() + UP * 0.15)
    b.move_to(rect.get_center() + DOWN * 0.19)
    return group


def plain_panel(title, width=3.3, height=0.8, fill=BLUE_PALE, stroke=BLUE, title_size=22):
    rect = RoundedRectangle(corner_radius=0.10, width=width, height=height,
                            stroke_color=stroke, stroke_width=1.5,
                            fill_color=fill, fill_opacity=1)
    txt = label(title, title_size, INK, weight="MEDIUM").move_to(rect.get_center())
    return VGroup(rect, txt)


def sequence_blocks(items, colors, width=1.15, height=0.6, gap=0.10, text_size=22):
    blocks = VGroup()
    for item, color in zip(items, colors):
        rect = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                                stroke_color=color, stroke_width=1.4,
                                fill_color=color, fill_opacity=0.17)
        txt = mono(item, text_size, INK)
        txt.move_to(rect.get_center())
        blocks.add(VGroup(rect, txt))
    blocks.arrange(RIGHT, buff=gap)
    return blocks


def section_title(scene, text, sub=None, dark=False):
    color = DARK_TEXT if dark else INK
    title = label(text, 34, color, weight="SEMIBOLD")
    title.to_edge(UP, buff=0.42).to_edge(LEFT, buff=0.62)
    scene.add(title)
    if sub:
        subtitle = label(sub, 18, SAND if dark else MUTED)
        subtitle.next_to(title, DOWN, buff=0.18, aligned_edge=LEFT)
        scene.add(subtitle)
    return title


class ContextAccumulationScene(Scene):
    """Slide 2: a context accumulates observations, then gets selectively compacted."""
    def construct(self):
        section_title(self, "A task is longer than a prompt", "A long-horizon agent accumulates state with every step")
        # Execution loop at left
        steps = [
            ("Read files", BLUE_PALE, BLUE),
            ("Run tests", SAND, OCHRE),
            ("Inspect logs", VIOLET_PALE, VIOLET),
            ("Revise plan", TEAL_PALE, TEAL),
        ]
        nodes = VGroup()
        for txt, fill, stroke in steps:
            r = RoundedRectangle(corner_radius=0.10, width=2.25, height=0.58,
                                 stroke_color=stroke, fill_color=fill, fill_opacity=1)
            t = label(txt, 19, INK)
            t.move_to(r.get_center())
            nodes.add(VGroup(r, t))
        nodes.arrange(DOWN, buff=0.23).move_to(LEFT * 3.15 + DOWN * 0.35)
        arrows = VGroup(*[
            Arrow(nodes[i].get_bottom(), nodes[i+1].get_top(), buff=0.07,
                  stroke_width=2, color=OCHRE, max_tip_length_to_length_ratio=0.22)
            for i in range(len(nodes)-1)
        ])
        self.play(LaggedStart(*[FadeIn(n, shift=UP*0.08) for n in nodes], lag_ratio=0.12), run_time=2.2)
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.14), run_time=1.6)

        # Context file at right
        file_rect = RoundedRectangle(corner_radius=0.12, width=6.1, height=4.35,
                                     stroke_color=SAND, stroke_width=1.8,
                                     fill_color=SURFACE, fill_opacity=1)
        file_rect.move_to(RIGHT * 3.35 + DOWN * 0.35)
        header_icon = RoundedRectangle(corner_radius=0.05, width=0.35, height=0.42,
                                       stroke_color=TEAL, fill_color=TEAL_PALE, fill_opacity=1)
        header_icon.move_to(file_rect.get_top() + DOWN*0.42 + LEFT*2.52)
        header = mono("context.md", 20, INK).next_to(header_icon, RIGHT, buff=0.13)
        header.set_y(header_icon.get_y())
        self.play(FadeIn(file_rect), FadeIn(header_icon), Write(header), run_time=1.3)

        lines = [
            ("SYSTEM: research assistant", BLUE),
            ("OBS: read 20 files", OCHRE),
            ("OBS: test failed on edge case", CORAL),
            ("OBS: 4 repeated stack traces", MUTED),
            ("FINDING: parser drops blank lines", TEAL),
            ("PLAN: patch parser, rerun tests", VIOLET),
        ]
        line_mobs = VGroup()
        for i, (txt, col) in enumerate(lines):
            m = mono(txt, 16, col)
            m.move_to(file_rect.get_left() + RIGHT*0.38 + UP*(1.15 - i*0.48))
            m.align_to(file_rect, LEFT).shift(RIGHT*0.38)
            line_mobs.add(m)
        for m in line_mobs:
            self.play(FadeIn(m, shift=RIGHT*0.12), run_time=0.64)
        # Mark redundancy and summarize it
        obsolete = SurroundingRectangle(VGroup(line_mobs[2], line_mobs[3]), color=CORAL,
                                        buff=0.10, stroke_width=1.6)
        note = label("repeated detail", 13, CORAL)
        note.next_to(obsolete, RIGHT, buff=0.12)
        self.play(Create(obsolete), FadeIn(note), run_time=1.0)
        compacted = VGroup(
            mono("FINDING: parser drops blank lines", 16, TEAL),
            mono("EVIDENCE: tests + 4 repeated traces", 16, MUTED),
            mono("NEXT: patch parser, rerun tests", 16, VIOLET),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        compacted.move_to(file_rect.get_center() + DOWN*0.25)
        self.play(FadeOut(VGroup(*line_mobs, obsolete, note)), run_time=1.1)
        self.play(LaggedStart(*[FadeIn(m, shift=UP*0.08) for m in compacted], lag_ratio=0.15), run_time=1.5)
        takeaway = label("What should survive into the next inference step?", 22, INK, weight="MEDIUM")
        takeaway.to_edge(DOWN, buff=0.32)
        self.play(Write(takeaway), run_time=1.1)
        self.wait(2.4)


class ScalingComparisonScene(Scene):
    """Slide 4: signature slide contrasting classical ML with agentic computation."""
    def construct(self):
        section_title(self, "How do we make ML computation scale?", "What exactly are we scaling?")
        # two large framed panels
        left_frame = RoundedRectangle(corner_radius=0.14, width=5.55, height=5.15,
                                      stroke_color=SAND, stroke_width=1.8,
                                      fill_color=SURFACE, fill_opacity=1).shift(LEFT*3.25 + DOWN*0.35)
        right_frame = RoundedRectangle(corner_radius=0.14, width=5.55, height=5.15,
                                       stroke_color=OCHRE, stroke_width=2,
                                       fill_color=SURFACE, fill_opacity=1).shift(RIGHT*3.25 + DOWN*0.35)
        self.play(FadeIn(left_frame), FadeIn(right_frame), run_time=0.9)
        lhead = label("CLASSICAL ML", 22, BLUE, weight="SEMIBOLD").move_to(left_frame.get_top()+DOWN*0.38)
        rhead = label("AGENTIC SYSTEMS", 22, TEAL, weight="SEMIBOLD").move_to(right_frame.get_top()+DOWN*0.38)
        lsub = label("Scale the computation", 17, MUTED).next_to(lhead, DOWN, buff=0.12)
        rsub = label("Scale stateful computation", 17, MUTED).next_to(rhead, DOWN, buff=0.12)
        self.play(Write(lhead), Write(rhead), FadeIn(lsub), FadeIn(rsub), run_time=1.2)
        # left pipeline
        left_nodes = VGroup()
        for txt in ["Dataset", "Model", "Inference"]:
            n = plain_panel(txt, width=3.35, height=0.75, fill=BLUE_PALE, stroke=BLUE, title_size=22)
            left_nodes.add(n)
        left_nodes.arrange(DOWN, buff=0.40).move_to(left_frame.get_center()+DOWN*0.18)
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN*0.1) for n in left_nodes], lag_ratio=0.18), run_time=1.8)
        left_arrows = VGroup(*[
            Arrow(left_nodes[i].get_bottom(), left_nodes[i+1].get_top(), buff=0.05,
                  color=BLUE, stroke_width=2.2, max_tip_length_to_length_ratio=0.22)
            for i in range(2)
        ])
        self.play(LaggedStart(*[Create(a) for a in left_arrows], lag_ratio=0.2), run_time=1.2)
        lmetrics = label("Batching · Parallelism · Memory · Throughput", 14, INK)
        lmetrics.next_to(left_frame.get_bottom(), UP, buff=0.18)
        self.play(FadeIn(lmetrics), run_time=0.8)
        # right loop
        agent_nodes = VGroup()
        for txt, fill, stroke in [("LLM inference", BLUE_PALE, BLUE),
                                  ("Tools + observations", SAND, OCHRE),
                                  ("Evolving state", VIOLET_PALE, VIOLET)]:
            n = plain_panel(txt, width=3.45, height=0.73, fill=fill, stroke=stroke, title_size=20)
            agent_nodes.add(n)
        agent_nodes.arrange(DOWN, buff=0.36).move_to(right_frame.get_center()+DOWN*0.1)
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN*0.1) for n in agent_nodes], lag_ratio=0.18), run_time=1.8)
        right_arrows = VGroup(*[
            Arrow(agent_nodes[i].get_bottom(), agent_nodes[i+1].get_top(), buff=0.05,
                  color=TEAL if i == 0 else OCHRE, stroke_width=2.2,
                  max_tip_length_to_length_ratio=0.22)
            for i in range(2)
        ])
        loop = CurvedArrow(agent_nodes[2].get_right()+RIGHT*0.04, agent_nodes[0].get_right()+RIGHT*0.04,
                           angle=TAU/4, color=TEAL, stroke_width=2.2, tip_length=0.16)
        self.play(LaggedStart(*[Create(a) for a in right_arrows], lag_ratio=0.2), Create(loop), run_time=1.6)
        rmetrics = label("Context · Memory · Control flow · Persistence", 14, INK)
        rmetrics.next_to(right_frame.get_bottom(), UP, buff=0.18)
        self.play(FadeIn(rmetrics), run_time=0.7)
        final = label("We scale a stateful program that repeatedly invokes a model.", 21, INK, weight="MEDIUM")
        final.to_edge(DOWN, buff=0.15)
        self.play(Write(final), run_time=1.3)
        self.wait(2.4)


class VirtualMemoryScene(Scene):
    """Slide 10: information moves between active context and persistent memory."""
    def construct(self):
        section_title(self, "Treat context as a working set", "Virtual context management: keep the active state useful and bounded")
        live = RoundedRectangle(corner_radius=0.14, width=10.2, height=1.45,
                                stroke_color=TEAL, stroke_width=2,
                                fill_color=TEAL_PALE, fill_opacity=1).shift(UP*1.65)
        live_title = label("LIVE CONTEXT", 23, TEAL, weight="SEMIBOLD").move_to(live.get_top()+DOWN*0.30)
        live_text = mono("goal  ·  current evidence  ·  next action", 17, INK).move_to(live.get_center()+DOWN*0.18)
        store = RoundedRectangle(corner_radius=0.14, width=10.2, height=1.75,
                                 stroke_color=VIOLET, stroke_width=2,
                                 fill_color=VIOLET_PALE, fill_opacity=1).shift(DOWN*1.35)
        store_title = label("EXTERNAL / PERSISTENT MEMORY", 22, VIOLET, weight="SEMIBOLD").move_to(store.get_top()+DOWN*0.32)
        store_text = mono("history  ·  documents  ·  detailed logs  ·  artifacts", 16, INK).move_to(store.get_center()+DOWN*0.22)
        self.play(FadeIn(live), FadeIn(store), Write(live_title), Write(store_title), run_time=1.6)
        self.play(Write(live_text), Write(store_text), run_time=1.2)
        # item moved out when no longer active - shifted towards outside to avoid text overlap
        item = RoundedRectangle(corner_radius=0.07, width=2.1, height=0.42,
                                stroke_color=CORAL, fill_color=CORAL_PALE, fill_opacity=1)
        item_txt = mono("old search logs", 13, INK).move_to(item.get_center())
        item_group = VGroup(item, item_txt).move_to(live.get_center()+RIGHT*3.75+DOWN*0.18)
        arrow_down = Arrow(item_group.get_bottom(), store.get_top()+RIGHT*3.75, buff=0.08,
                           color=VIOLET, stroke_width=2.5)
        self.play(FadeIn(item_group), run_time=0.7)
        self.play(Create(arrow_down), item_group.animate.move_to(store.get_center()+RIGHT*3.75), run_time=1.9)
        self.play(FadeOut(item_group), FadeOut(arrow_down), run_time=0.7)
        # useful fact moves back in - shifted towards outside to avoid text overlap
        fact = RoundedRectangle(corner_radius=0.07, width=2.3, height=0.42,
                                stroke_color=SAGE, fill_color=SAGE_PALE, fill_opacity=1)
        fact_txt = mono("verified finding", 13, INK).move_to(fact.get_center())
        fact_group = VGroup(fact, fact_txt).move_to(store.get_center()+LEFT*3.75+UP*0.25)
        arrow_up = Arrow(fact_group.get_top(), live.get_bottom()+LEFT*3.75, buff=0.08,
                         color=SAGE, stroke_width=2.5)
        self.play(FadeIn(fact_group), run_time=0.7)
        self.play(Create(arrow_up), fact_group.animate.move_to(live.get_center()+LEFT*3.75+DOWN*0.18), run_time=1.9)
        self.play(FadeOut(fact_group), FadeOut(arrow_up), run_time=0.7)
        takeaway = label("The model needs a useful working set—not every past token.", 21, INK, weight="MEDIUM")
        takeaway.to_edge(DOWN, buff=0.28)
        self.play(Write(takeaway), run_time=1.1)
        self.wait(2.0)


class PrefixCacheScene(Scene):
    """Slide 19: common prefix reuse versus a middle-context edit."""
    def construct(self):
        section_title(self, "Prefix caching has a structural assumption", "Reuse stops at the first mismatch")
        before = label("Previous context", 20, INK, weight="MEDIUM").move_to(UP*2.35)
        row1 = sequence_blocks(["A", "B", "C", "D", "E"], [SAGE]*5, width=1.35, height=0.72, text_size=24)
        row1.move_to(UP*1.65)
        newlabel = label("Append-only request", 20, INK, weight="MEDIUM").move_to(UP*0.55)
        row2 = sequence_blocks(["A", "B", "C", "D", "E", "F"], [SAGE]*5+[TEAL], width=1.05, height=0.68, text_size=22)
        row2.move_to(DOWN*0.05)
        good = label("Matching prefix reused", 17, SAGE, weight="MEDIUM").move_to(DOWN*0.65)
        self.play(Write(before), FadeIn(row1), run_time=1.5)
        self.play(Write(newlabel), FadeIn(row2), Write(good), run_time=1.7)
        self.wait(1.4)
        edithead = label("Now edit the middle", 20, INK, weight="MEDIUM").move_to(DOWN*1.35)
        row3 = sequence_blocks(["A", "B", "X", "D", "E"], [SAGE, SAGE, CORAL, CORAL, CORAL], width=1.15, height=0.62, text_size=22)
        row3.move_to(DOWN*2.1)
        note = label("After the first mismatch, suffix states may need re-prefilling.", 17, CORAL)
        note.to_edge(DOWN, buff=0.20)
        self.play(Write(edithead), FadeIn(row3), run_time=1.3)
        self.play(Write(note), run_time=1.0)
        self.wait(2.2)


class CacheBlendScene(Scene):
    """Slide 20: reuse cached retrieved chunks with selective recomputation."""
    def construct(self):
        section_title(self, "CacheBlend: context is not always one prefix", "RAG chunks may be reusable even when they occur in different positions")
        chunks = VGroup()
        specs = [("Chunk A", BLUE_PALE, BLUE), ("Chunk B", TEAL_PALE, TEAL), ("Chunk C", VIOLET_PALE, VIOLET)]
        for name, fill, stroke in specs:
            r = RoundedRectangle(corner_radius=0.12, width=2.75, height=0.80,
                                 stroke_color=stroke, stroke_width=1.7,
                                 fill_color=fill, fill_opacity=1)
            t = label(name, 21, INK, weight="MEDIUM").move_to(r.get_center())
            chunks.add(VGroup(r,t))
        chunks.arrange(DOWN, buff=0.30).move_to(LEFT*4.0+DOWN*0.1)
        caches = VGroup()
        for i, c in enumerate(chunks):
            icon = RoundedRectangle(corner_radius=0.07, width=1.35, height=0.44,
                                     stroke_color=SAGE, fill_color=SAGE_PALE, fill_opacity=1)
            txt = mono("cached KV", 14, INK).move_to(icon.get_center())
            caches.add(VGroup(icon,txt).next_to(c, RIGHT, buff=0.22))
        arrows = VGroup(*[
            Arrow(chunks[i].get_right(), caches[i].get_left(), buff=0.05,
                  color=SAGE, stroke_width=1.8) for i in range(3)
        ])
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT*0.1) for c in chunks], lag_ratio=0.15), run_time=1.6)
        self.play(LaggedStart(*[FadeIn(c) for c in caches], *[Create(a) for a in arrows], lag_ratio=0.1), run_time=1.6)
        merge = RoundedRectangle(corner_radius=0.14, width=3.55, height=1.25,
                                 stroke_color=OCHRE, stroke_width=2,
                                 fill_color=SAND, fill_opacity=0.65).move_to(RIGHT*3.3+UP*0.2)
        merge_t = label("New context", 22, INK, weight="MEDIUM").move_to(merge.get_center()+UP*0.20)
        merge_sub = label("selective recomputation", 16, INK).move_to(merge.get_center()+DOWN*0.20)
        merge_group = VGroup(merge, merge_t, merge_sub)
        gather_arrows = VGroup(*[
            Arrow(caches[i].get_right(), merge.get_left()+UP*(0.38-i*0.38), buff=0.10,
                  color=OCHRE, stroke_width=1.8) for i in range(3)
        ])
        self.play(LaggedStart(*[Create(a) for a in gather_arrows], lag_ratio=0.15), FadeIn(merge_group), run_time=1.8)
        takeaway = label("Reuse cached states where possible; recompute selected states.", 20, INK, weight="MEDIUM")
        takeaway.to_edge(DOWN, buff=0.30)
        self.play(Write(takeaway), run_time=1.0)
        self.wait(2.0)


class CLMContextEditScene(Scene):
    """Slide 23: illustrate context as a mutable file."""
    def construct(self):
        section_title(self, "Context becomes an editable file", "Illustrative view of the CLM abstraction")
        # file surface
        doc = RoundedRectangle(corner_radius=0.14, width=7.9, height=4.5,
                               stroke_color=SAND, stroke_width=1.8,
                               fill_color=SURFACE, fill_opacity=1).move_to(LEFT*2.3+DOWN*0.15)
        head_icon = RoundedRectangle(corner_radius=0.05, width=0.35, height=0.42,
                                     stroke_color=TEAL, fill_color=TEAL_PALE, fill_opacity=1)
        head_icon.move_to(doc.get_top()+DOWN*0.42+LEFT*3.25)
        head = mono("context.md", 20, INK).next_to(head_icon, RIGHT, buff=0.14).set_y(head_icon.get_y())
        self.play(FadeIn(doc), FadeIn(head_icon), Write(head), run_time=1.3)
        original = VGroup(
            mono("GOAL: Compare two hypotheses", 18, INK),
            mono("OBS: read 40 documents", 18, MUTED),
            mono("OBS: repeated result from file A", 18, CORAL),
            mono("OBS: repeated result from file B", 18, CORAL),
            mono("FINDING: H1 fits 3/4 observations", 18, TEAL),
            mono("NEXT: run discriminating test", 18, VIOLET),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36)
        original.move_to(doc.get_center()+DOWN*0.12)
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT*0.08) for x in original], lag_ratio=0.11), run_time=2.0)
        edit_badge = RoundedRectangle(corner_radius=0.09, width=2.25, height=0.7,
                                      stroke_color=OCHRE, fill_color=SAND, fill_opacity=1)
        edit_t = label("Model edits file", 18, INK, weight="MEDIUM").move_to(edit_badge.get_center())
        edit = VGroup(edit_badge, edit_t).move_to(RIGHT*4.25+UP*0.4)
        arrow = Arrow(doc.get_right()+UP*0.12, edit.get_left()+UP*0.12, buff=0.12, color=OCHRE, stroke_width=2.5)
        sync = CurvedArrow(edit.get_left()+DOWN*0.18, doc.get_right()+DOWN*0.18,
                           angle=-TAU/6, color=TEAL, stroke_width=2.2, tip_length=0.16)
        self.play(Create(arrow), FadeIn(edit), run_time=1.1)
        self.play(Create(sync), run_time=1.0)
        edited = VGroup(
            mono("GOAL: Compare two hypotheses", 18, INK),
            mono("EVIDENCE: H1 fits 3/4 observations", 18, TEAL),
            mono("REMOVED: redundant observations", 18, CORAL),
            mono("NEXT: run discriminating test", 18, VIOLET),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.43)
        edited.move_to(doc.get_center()+DOWN*0.1)
        self.play(FadeOut(original), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(x, shift=UP*0.07) for x in edited], lag_ratio=0.12), run_time=1.6)
        note = label("The next inference uses the edited context.", 18, INK, weight="MEDIUM")
        note.to_edge(DOWN, buff=0.28)
        self.play(Write(note), run_time=0.9)
        self.wait(2.2)


class SuffixCacheReuseScene(Scene):
    """Slide 32: standard prefix reuse vs. Suffix Cache Reuse."""
    def construct(self):
        section_title(self, "Suffix Cache Reuse", "Reuse surviving suffix state after a context edit")
        # original sequence
        old_label = label("Before edit", 19, INK, weight="MEDIUM").move_to(UP*2.35)
        old = sequence_blocks(["A", "B", "C"], [SAGE, BLUE, SAGE], width=1.55, height=0.76, text_size=24)
        old.move_to(UP*1.68)
        self.play(Write(old_label), FadeIn(old), run_time=1.3)
        edit_label = label("Edit B → B′", 19, INK, weight="MEDIUM").move_to(UP*0.88)
        new = sequence_blocks(["A", "B′", "C"], [SAGE, CORAL, CORAL], width=1.55, height=0.76, text_size=24)
        new.move_to(UP*0.22)
        self.play(Write(edit_label), FadeIn(new), run_time=1.3)
        # two strategies side by side
        left_head = label("Standard prefix reuse", 19, BLUE, weight="MEDIUM").move_to(LEFT*3.2+DOWN*0.85)
        right_head = label("Suffix Cache Reuse", 19, SAGE, weight="MEDIUM").move_to(RIGHT*3.1+DOWN*0.85)
        left = sequence_blocks(["A", "B′", "C"], [SAGE, CORAL, CORAL], width=1.10, height=0.62, text_size=21)
        left.move_to(LEFT*3.2+DOWN*1.55)
        right = sequence_blocks(["A", "B′", "C"], [SAGE, CORAL, SAGE], width=1.10, height=0.62, text_size=21)
        right.move_to(RIGHT*3.1+DOWN*1.55)
        left_note = label("Reuse A; prefill B′ + C", 15, CORAL).move_to(left.get_bottom()+DOWN*0.35)
        right_note = label("Reuse A + surviving C", 15, SAGE).move_to(right.get_bottom()+DOWN*0.35)
        div = Line(UP*0.0+DOWN*0.65, DOWN*2.7, color=SAND, stroke_width=1.5).move_to(DOWN*1.55)
        self.play(Write(left_head), Write(right_head), FadeIn(left), FadeIn(right), Create(div), run_time=1.6)
        self.play(FadeIn(left_note), FadeIn(right_note), run_time=0.9)
        caveat = label("SCR is an empirical reuse approximation, not exact recomputation.", 16, MUTED)
        caveat.to_edge(DOWN, buff=0.18)
        self.play(Write(caveat), run_time=1.0)
        self.wait(2.2)


class OSAnalogyScene(Scene):
    """Slide 44: full OS analogy recap immediately before the final thesis slide."""
    def construct(self):
        section_title(self, "The complete OS analogy", "An organizing analogy for the emerging context runtime")
        # three column headers shifted down to avoid overlapping the subtitle
        headers = [label("COMPUTER SYSTEM", 17, BLUE, weight="SEMIBOLD"),
                   label("AGENT EQUIVALENT", 17, TEAL, weight="SEMIBOLD"),
                   label("SYSTEMS QUESTION", 17, OCHRE, weight="SEMIBOLD")]
        xs = [-4.25, -0.25, 4.15]
        for h, x in zip(headers, xs):
            h.move_to([x, 2.18, 0])
        self.play(LaggedStart(*[Write(h) for h in headers], lag_ratio=0.12), run_time=1.3)
        rows = [
            ("CPU", "LLM inference", "Runs model computation"),
            ("Working set", "Live context", "What must be active now?"),
            ("RAM / disk", "Fast / persistent memory", "Where should state live?"),
            ("Page replacement", "Context selection / compaction", "What leaves context?"),
            ("Cache", "KV-cache reuse", "What work can be reused?"),
            ("Process state", "Agent state / task ledger", "What has happened?"),
            ("System calls", "Tool calls / MCP", "Which external actions?"),
            ("Libraries", "Skills / procedures", "How is know-how loaded?"),
            ("Scheduler", "Agent runtime / harness", "How is work coordinated?"),
            ("Memory protection", "Trust / permissions", "Who can modify state?"),
        ]
        groups = VGroup()
        for i, (a,b,c) in enumerate(rows):
            y = 1.70 - i*0.42
            fill = SURFACE if i%2==0 else "#F2ECE3"
            r = Rectangle(width=12.2, height=0.38, stroke_width=0,
                          fill_color=fill, fill_opacity=1).move_to([0,y,0])
            t1 = label(a, 15, INK).move_to([-4.25,y,0])
            t2 = label(b, 15, TEAL).move_to([-0.25,y,0])
            t3 = label(c, 14, INK).move_to([4.15,y,0])
            groups.add(VGroup(r,t1,t2,t3))
        self.play(LaggedStart(*[FadeIn(g, shift=UP*0.04) for g in groups], lag_ratio=0.08), run_time=2.8)
        foot = label("Analogy, not equivalence: token contexts, attention states, and OS memory have different mechanics.", 14, MUTED)
        foot.to_edge(DOWN, buff=0.18)
        self.play(Write(foot), run_time=1.0)
        self.wait(2.4)


class ContextDimensionsScene(Scene):
    """Optional extra asset for updated Slide 6: what / how / where dimensions."""
    def construct(self):
        section_title(self, "Three dimensions of context", "A presenter-defined framework: information, policy, and control")
        data = [
            ("WHAT?", "Information", "RAG · Memory · Skills", TEAL_PALE, TEAL),
            ("HOW?", "Policy", "Inspect · Edit · Compress", VIOLET_PALE, VIOLET),
            ("WHERE?", "Control", "Harness · CLM · Runtime", BLUE_PALE, BLUE),
        ]
        cards = VGroup()
        for tag, title, body, fill, stroke in data:
            r = RoundedRectangle(corner_radius=0.12, width=3.55, height=2.5,
                                  stroke_color=stroke, stroke_width=1.5,
                                  fill_color=SURFACE, fill_opacity=1)
            t = label(tag, 19, stroke, weight="SEMIBOLD").move_to(r.get_top()+DOWN*0.38)
            h = label(title, 25, INK, weight="MEDIUM").move_to(r.get_center()+UP*0.15)
            b = label(body, 15, MUTED).move_to(r.get_center()+DOWN*0.47)
            cards.add(VGroup(r,t,h,b))
        cards.arrange(RIGHT, buff=0.35).move_to(DOWN*0.15)
        self.play(LaggedStart(*[FadeIn(c, shift=UP*0.08) for c in cards], lag_ratio=0.18), run_time=2.0)
        for c in cards:
            self.play(Indicate(c, color=OCHRE, scale_factor=1.02), run_time=0.56)
        note = label("These dimensions interact; they are not the same design decision.", 20, INK, weight="MEDIUM")
        note.to_edge(DOWN, buff=0.32)
        self.play(Write(note), run_time=1.0)
        self.wait(1.2)
