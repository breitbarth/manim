"""Animate the seven pennies that grow a three-by-three square into four by four.

Example for Aaron Breitbarth's Thought Math project, developed with artificial
intelligence assistance using the Manim Community animation engine.
"""

from manim import Circle, FadeIn, LaggedStart, LEFT, RIGHT, Scene, Text, UP, VGroup


class PennyBorder(Scene):
    def construct(self):
        ink = "#202C36"
        copper = "#A34419"
        self.camera.background_color = "#FFF9ED"

        def penny(row, column, new=False):
            coin = Circle(radius=0.32, color=copper if new else ink, stroke_width=4)
            if new:
                coin.set_fill(copper, opacity=1)
            return coin.move_to([-4.9 + 0.84 * column, 1.35 - 0.84 * row, 0])

        def caption(words, height, size=34, color=ink):
            return Text(words, font_size=size, color=color).move_to(
                [0, height, 0], aligned_edge=LEFT
            )

        title = Text("Grow a square without moving a penny", color=ink, font_size=40)
        title.to_edge(UP, buff=0.4)
        old = VGroup(*(penny(row, col) for row in range(3) for col in range(3)))
        right = VGroup(*(penny(row, 3, new=True) for row in range(3)))
        bottom = VGroup(*(penny(3, col, new=True) for col in range(4)))

        self.add(title, old, caption("Start with 9.", 1.6))
        self.wait(1.5)
        self.play(
            LaggedStart(*(FadeIn(coin) for coin in right), lag_ratio=0.26),
            FadeIn(caption("3 down the side", 0.7, color=copper)),
            run_time=1.3,
        )
        self.play(
            LaggedStart(*(FadeIn(coin) for coin in bottom), lag_ratio=0.26),
            FadeIn(caption("4 across the bottom", -0.08, color=copper)),
            run_time=1.5,
        )
        answer = caption("9 + 7 = 16", -1.22, size=44)
        self.play(FadeIn(answer, shift=0.12 * RIGHT))
        prompt = Text(
            "Your turn: grow 2 rows of 5 into 3 rows of 6. How many new pennies?",
            font_size=23,
            color=ink,
        )
        prompt.move_to([0, -2.9, 0])
        self.play(FadeIn(prompt))
        self.wait(2.4)
