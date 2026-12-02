from manim import *

class VideoAnimasi(Scene):
    def construct(self):
        judul = Text("Video Animasi", font_size=64, gradient=(BLUE, GREEN))
        self.play(Write(judul))
        self.wait(0.5)
        self.play(judul.animate.scale(0.6).to_edge(UP))

        bentuk = Square(color=YELLOW, fill_opacity=0.5)
        self.play(Create(bentuk))
        self.play(bentuk.animate.rotate(PI / 2).set_color(RED))
        self.play(Transform(bentuk, Circle(color=BLUE, fill_opacity=0.5)))
        self.play(bentuk.animate.shift(LEFT * 4))

        sumbu = Axes(
            x_range=[0, 4],
            y_range=[0, 8],
            x_length=4,
            y_length=3,
        ).shift(RIGHT * 2 + DOWN * 0.5)
        kurva = sumbu.plot(lambda x: x ** 2 / 2, color=GREEN)
        self.play(Create(sumbu), run_time=1)
        self.play(Create(kurva), run_time=2)
        self.wait()

        self.play(*[FadeOut(m) for m in self.mobjects])
        akhir = Text("Terima kasih!", font_size=56)
        self.play(FadeIn(akhir, shift=UP))
        self.wait(1)
