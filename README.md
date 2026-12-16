# Manim Geometry

A geometry layer for [Manim](https://www.manim.community/). You describe a construction with points, lines and circles, and when a point moves, everything built from it moves too.

<p align="center">
  <img src="assets/well-known-lemma.gif" width="480" alt="P and Q slide along chord BC; the circle through P, Q, P′, Q′ follows them">
</p>

I wrote it in the summer of 2024 to make videos about olympiad geometry for my YouTube channel, [V-Geometry](https://www.youtube.com/@v-geometry).

> [!NOTE]
> The library's source code is lost. This repository keeps what survived: one scene written with it, my design notes, and clips rendered with it.

## Why I wrote it

Manim draws shapes at fixed coordinates. It doesn't know that P′ is the second intersection of line MP with the circle, so when P moves, P′ stays where it was. The usual fix is to wrap every dependent shape in `always_redraw` and recompute its position inside a lambda. With a dozen objects this gets messy, and it causes a second problem: a shape that is rebuilt every frame ignores Manim's own animations, so you can't flash it or move it with `.animate`.

I wanted to write the construction once, as geometry, and still animate any object the usual Manim way.

## How it worked

The package had three layers.

**Geometry.** `Point`, `Line` and `Circle` with no Manim dependency. A point is a complex number, so rotation and scaling are plain arithmetic. On top of them sit more than twenty constructions: intersections, perpendiculars, bisectors, tangents, common tangents, radical axis and center, power of a point, circumcircle, incircle, triangle centers.

**MG objects.** `MGdot`, `MGline`, `MGcircle` and `MGmarker` pair a geometry object with its style. `to_manim()` turns one into a mobject, and `from_manim()` reads the geometry back after Manim has moved the mobject.

**Updater.** It registers objects with the scene and runs one update function per frame that recomputes the construction. Each object is in one of two modes. In the first, it is redrawn from its geometry every frame. In the second, it is a regular mobject that Manim animations can move and recolor, and the geometry is read back from it. `unsync()` and `sync_to_manim()` switch between the two in the middle of a scene.

Here is the core of the [example scene](examples/well_known_lemma.py), shortened:

```python
from manim import *
from mgeometry.updater import Updater
from mgeometry.geometry.mgobjects import *


class GeometryAnimation(MovingCameraScene):
    def construct(self):
        updater = Updater(self)

        w = MGcircle(geo.Circle(geo.Point(0, 0), 3))
        B = MGdot(w.c.point(-155 / 180 * PI))
        C = MGdot(w.c.point(-25 / 180 * PI))
        M = MGdot(w.c.point(-PI / 2))
        BC = MGline(geo.Line(B.p, C.p))

        P = MGdot(BC.l.point(0.3))
        Q = MGdot(BC.l.point(0.6))
        P0, Q0 = MGdot(), MGdot()
        l_P, l_Q = MGline(), MGline()
        omega = MGcircle(color=ManimColor("#5FA8D3"))

        for obj in (w, B, C, M, BC, P0, Q0, l_P, l_Q, omega):
            updater.add(obj)
        updater.add(P, is_sync_to_manim=False)
        updater.add(Q, is_sync_to_manim=False)

        def construction():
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

        updater.set_updater_function(construction, call_updater=True)

        self.play(
            updater[P].animate.move_to(BC.l.point(0.2).arr()),
            updater[Q].animate.move_to(BC.l.point(0.7).arr()),
        )
```

P and Q are added with `is_sync_to_manim=False`, so the final `self.play` moves them with an ordinary Manim animation. P′, Q′, the lines and ω are recomputed from their positions every frame.

The full file is about 270 lines. It draws the lemma from the first video: M is the midpoint of arc BC, P and Q lie on BC, and lines MP and MQ meet the circle again at P′ and Q′. Then P, Q, P′ and Q′ lie on one circle, because MP · MP′ = MQ · MQ′ = MB². The scene moves P and Q along BC to show that this holds for any position. It won't run without the library.

## Videos

Clips from the channel's videos, rendered at 4K and 60 fps.

| | | |
|:---:|:---:|:---:|
| <img src="assets/pascal.gif" width="260" alt="Pascal's theorem: the three intersection points stay on one line"> | <img src="assets/two-circles.gif" width="260" alt="Two circles and their common tangents"> | <img src="assets/parabola.gif" width="260" alt="A parabola appears as the envelope of lines"> |
| Pascal's theorem for a circle, then for a parabola and a hyperbola | Two circles: lines through the tangency points of the common tangents meet on the line of centers | The channel intro: the parabola y = x² as an envelope of lines |

## Design notes

I designed the API on paper: classes, method signatures, defaults and a sketch of the `Updater`. The notes are in Russian, so I transcribed them into English in [docs/design.md](docs/design.md). The scans are in [docs/design-notes.pdf](docs/design-notes.pdf).

## Repository layout

```
assets/                  GIF previews cut from the rendered videos
docs/design.md           API design, transcribed from the notes
docs/design-notes.pdf    the original handwritten notes
examples/                the surviving scene
```
