from manim import *
import mgeometry.settings
from mgeometry.updater import Updater
from mgeometry.geometry.mgobjects import *


class GeometryAnimation(MovingCameraScene):
    def construct(self):
        self.camera.frame.scale(1.5)

        updater = Updater(self)

        w = MGcircle(geo.Circle(geo.Point(0, 0), 3), z_index=-1)

        B = MGdot(w.c.point(-155 / 180 * PI))
        C = MGdot(w.c.point(-25 / 180 * PI))
        BC = MGline(geo.Line(B.p, C.p), z_index=-1)

        M = MGdot(w.c.point(-PI / 2))
        MB = MGline(geo.Line(M.p, M.p + (B.p - M.p) * 1.5), z_index=-1, color=ManimColor("#5FA8D3"))

        marker_BM = MGmarker(
            center=geo.middle_of_arc(B.p, M.p, w.c),
            obj=w.c,
            count=1,
            marker=Text("|", font_size=24),
            color=DEFAULT_DOT_STROKE_COLOR
        )
        marker_CM = MGmarker(
            center=geo.middle_of_arc(C.p, M.p, w.c),
            obj=w.c,
            count=1,
            marker=Text("|", font_size=24),
            color=DEFAULT_DOT_STROKE_COLOR
        )

        P = MGdot(BC.l.point(0.3), z_index=1)
        Q = MGdot(BC.l.point(0.6), z_index=1)

        l_P = MGline(z_index=-1)
        l_Q = MGline(z_index=-1)

        P0 = MGdot()
        Q0 = MGdot()

        omega = MGcircle(z_index=-1, color=ManimColor("#5FA8D3"))

        updater.add(w)
        updater.add(B)
        updater.add(C)
        updater.add(BC)
        updater.add(M)
        updater.add(MB, is_sync_to_manim=False)
        updater.add(marker_BM)
        updater.add(marker_CM)
        updater.add(P, is_sync_to_manim=False)
        updater.add(Q, is_sync_to_manim=False)
        updater.add(P0)
        updater.add(Q0)
        updater.add(l_P)
        updater.add(l_Q)
        updater.add(omega)

        updater.unsync(B)
        updater.unsync(C)
        updater.unsync(M)
        updater.unsync(marker_BM)
        updater.unsync(marker_CM)

        def updater_function():
            intersections1 = geo.intersections(geo.Line(M.p, P.p), w.c)
            if len(intersections1) == 2:
                P0.p = intersections1[0] if intersections1[0] != P else intersections1[1]
            else:
                P0.p = intersections1[0]

            intersections2 = geo.intersections(geo.Line(M.p, Q.p), w.c)
            if len(intersections2) == 2:
                Q0.p = intersections2[0] if intersections2[0] != Q else intersections2[1]
            else:
                Q0.p = intersections2[0]

            l_P.l = geo.Line(M.p, P0.p)
            l_Q.l = geo.Line(M.p, Q0.p)

            omega.c = geo.circumcircle(P0.p, Q0.p, P.p)

        updater.set_updater_function(updater_function, call_updater=True)

        self.wait(0.5)

        self.play(Create(updater[w]))
        self.play(Create(updater[B]), Create(updater[C]))
        self.play(Create(updater[BC]))
        self.play(Create(updater[M]))
        self.play(FadeIn(updater[marker_BM], updater[marker_CM]))

        self.wait(0.25)

        self.play(Create(updater[P]), Create(updater[Q]))
        self.play(Create(updater[l_P]), Create(updater[l_Q]))
        self.play(Create(updater[P0]), Create(updater[Q0]))

        self.wait(0.25)

        updater.unsync(P0)
        updater.unsync(Q0)
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P.stroke_color),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P0.stroke_color),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q0.stroke_color),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P.stroke_color),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P0.stroke_color),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q0.stroke_color),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
        )
        updater.sync_to_manim(P0)
        updater.sync_to_manim(Q0)

        self.wait(1)

        self.play(
            updater[P].animate(run_time=1.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.35).arr()),
            updater[Q].animate(run_time=1.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.55).arr())
        )
        self.wait(0.25)
        self.play(
            updater[P].animate(run_time=2.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.2).arr()),
            updater[Q].animate(run_time=2.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.7).arr())
        )
        self.wait(0.25)
        self.play(
            updater[P].animate(run_time=2, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.3).arr()),
            updater[Q].animate(run_time=2, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.6).arr())
        )
        self.wait(0.25)

        updater.unsync(P0)
        updater.unsync(Q0)
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P.stroke_color),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P0.stroke_color),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q0.stroke_color),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P.stroke_color),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(P0.stroke_color),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q0.stroke_color),
        )
        self.play(
            updater[P].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[P0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
            updater[Q0].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK),
        )
        updater.sync_to_manim(P0)
        updater.sync_to_manim(Q0)

        self.wait(1)

        self.play(Create(updater[omega], run_time=2, rate_func=rate_functions.ease_in_out_sine))

        self.wait(0.25)
        self.play(
            updater[P].animate(run_time=1.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.35).arr()),
            updater[Q].animate(run_time=1.5, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.55).arr())
        )
        self.wait(0.25)
        self.play(
            updater[P].animate(run_time=3, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.2).arr()),
            updater[Q].animate(run_time=3, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.7).arr())
        )
        self.wait(0.25)
        self.play(
            updater[P].animate(run_time=2, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.3).arr()),
            updater[Q].animate(run_time=2, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.6).arr())
        )

        self.wait(1)

        self.play(
            updater[P].animate(run_time=4, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(0.6).arr()),
            updater[Q].animate(run_time=4, rate_func=rate_functions.ease_in_out_sine).move_to(BC.l.point(1.0).arr())
        )
        self.remove(updater[B])

        self.wait(0.25)

        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK)
        )

        self.wait(1)

        self.play(Create(updater[MB], run_time=1.5, rate_func=rate_functions.ease_in_out_sine))

        self.wait(1)

        self.camera.frame.save_state()
        self.play(self.camera.frame.animate(run_time=2).scale(0.5).move_to(B.p.arr()))

        self.wait(0.25)

        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(Q.stroke_color)
        )
        self.play(
            updater[Q].animate(run_time=0.5, rate_func=rate_functions.ease_in_out_sine).set_fill(BLACK)
        )

        self.wait(1)

        self.play(Restore(self.camera.frame, run_time=2))

        updater.unsync(w)
        updater.unsync(B)
        updater.unsync(C)
        updater.unsync(M)
        updater.unsync(marker_BM)
        updater.unsync(marker_CM)
        updater.unsync(BC)
        updater.unsync(P)
        updater.unsync(Q)
        updater.unsync(P0)
        updater.unsync(Q0)
        updater.unsync(l_P)
        updater.unsync(l_Q)
        updater.unsync(omega)
        updater.unsync(MB)

        self.play(FadeOut(
            updater[w], updater[B], updater[C], updater[M], updater[marker_BM], updater[marker_CM], updater[BC],
            updater[P], updater[Q], updater[P0], updater[Q0], updater[l_P], updater[l_Q], updater[omega],
            updater[MB]
        ))
