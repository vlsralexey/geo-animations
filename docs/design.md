# Design notes

An English transcription of my handwritten notes from 2024 ([design-notes.pdf](design-notes.pdf)). I wrote them before and during the work on the library, so a few names differ from the final code. Where the [example scene](../examples/well_known_lemma.py) shows the final name, I use it and give the name from the notes in parentheses.

The package had three parts: plain geometry, MG objects that wrap geometry for Manim, and the `Updater` that ties them to a scene.

## Geometry

### Point

A point `(x, y)` is stored as the complex number `x + yi`.

| Parameter | Type | Default |
|---|---|---|
| `x` | float | `0` |
| `y` | float | `0` |

Methods:

- `arg()`: the argument of `x + yi`
- `abs()`, `norm()`
- `arr(z=0)`: returns `[x, y, z]`, the format Manim expects

Dunder methods: `repr`, `add`/`radd`, `sub`/`rsub`, `mul`/`rmul`, `truediv`/`rtruediv`, `pow`, `complex`, `eq`/`ne`, `pos`/`neg`. For `+ - * /` the other operand is a `Point` or a `float`.

### Line

A line through two points.

| Parameter | Type | Default |
|---|---|---|
| `start_point` | Point | `Point(0, 0)` |
| `end_point` | Point | `Point(1, 0)` |

Methods:

- `angle()`: slope angle in `(-π, π]`
- `sharpangle()`: slope angle in `(-π/2, π/2]`
- `point(t) = start_point * t + (1 - t) * end_point`: parametrizes the line

Dunder methods: `repr`, `eq`/`ne`, `add`/`radd`, `sub`/`rsub`, `mul`/`rmul`, `truediv`, `pos`/`neg`. Arithmetic applies to both `start_point` and `end_point`, so the other operand is a `Point` or a `float`.

### Circle

| Parameter | Type | Default |
|---|---|---|
| `center` | Point | `Point(0, 0)` |
| `radius` | float | `1` |

Methods:

- `point(t) = center + Point(cos t, sin t) * radius`: parametrizes the circle
- `get_arg(x) = (x - center).arg()`: the parameter `t` of a point on the circle

Dunder methods: `repr`, `eq`/`ne`.

### Functions

1. `intersections(a, b)` (`intersection` in the notes): `a` and `b` are lines or circles
2. `parallel(M, l)`: the line through `M` parallel to `l`
3. `perpendicular(M, l)`
4. `perpendicular_foot(M, l)`
5. `perpendicular_bisector(l)`
6. `bisector(l1, l2, other_angle=False)`
7. `distance(M, l)`
8. `sameside(M, N, l)`: whether `M` and `N` lie on the same side of `l`
9. `reverse()`: swaps `start_point` and `end_point`
10. `is_parallel(l1, l2)`
11. `is_concurrent(p1, p2, p3)`: lines or circles
12. `is_perpendicular(p1, p2)`: lines or circles
13. `tangents(M, c)`: tangents from `M` to `c`
14. `tangent_from_point_on_circle(M, c)`
15. `common_tangents(c1, c2)`
16. `radical_line(c1, c2)`
17. `radical_center(c1, c2, c3)`
18. `power(M, c)`
19. `circumcircle(A, B, C)`
20. `incircle(A, B, C)`
21. `triangle_center(A, B, C, k)`
22. `triangle_bisector(A, B, C)`
23. `point_arg_abs(x, l)`

The example scene also uses `middle_of_arc(A, B, c)`, which isn't in the notes.

## MG objects

Each MG object holds a geometry object plus its style, and converts in both directions:

- `to_manim()` builds a Manim mobject from the current geometry
- `from_manim(mobject)` reads the geometry back from a mobject that Manim has moved

Every object also gets an `__id__` from the `Updater`.

### MGdot

| Parameter | Type | Default |
|---|---|---|
| `p` (init argument `point`) | Point | `Point()` |
| `radius` | float | `0.08` |
| `stroke_width` | float | `0` |
| `fill_opacity` | float | `1.0` |
| `color` | ManimColor | `#FFFFFF` |
| `z` | float | `0` |

### MGline

| Parameter | Type | Default |
|---|---|---|
| `l` (init argument `line`) | Line | `Line()` |
| `color` | ManimColor | `#FFFFFF` |
| `buff` | float | `0` |
| `z` | float | `0` |

### MGcircle

| Parameter | Type | Default |
|---|---|---|
| `c` (init argument `circle`) | Circle | `Circle()` |
| `color` | ManimColor | `#FC6255` |
| `fill_color` | ManimColor | |
| `stroke_color` | ManimColor | |
| `fill_opacity` | float | |
| `z` | float | |

### MGobject

Wraps any existing Manim mobject so the `Updater` can manage it. The only init argument is `mobject`.

## Working with the scene

The notes end with a sketch of the `Updater`. Here it is as Python, with repeated lookups pulled into a local variable:

```python
class UpdaterObject:
    def __init__(self, mgobject, mobject, is_sync):
        self.mgobject = mgobject
        self.mobject = mobject
        self.is_sync = is_sync


class Updater:
    def __init__(self, scene):
        self.scene = scene
        self.objects = dict()
        self.updater_mobject = Mobject()
        scene.add(self.updater_mobject)
        self.__new_id__ = 1

    def add(self, mgobject, is_sync=True):
        current_id = self.__new_id__
        self.__new_id__ += 1
        self.objects[current_id] = UpdaterObject(
            mgobject, mgobject.to_manim(), is_sync
        )

        def mobject_redraw():
            return self.objects[current_id].mgobject.to_manim()

        if is_sync:
            self.objects[current_id].mobject = always_redraw(mobject_redraw)

    def set_updater_function(self, func):
        self.updater_mobject.clear_updaters()
        self.updater_mobject.add_updater(lambda x: func(), index=0)

    def sync(self, mgobject, add=True):
        current_id = mgobject.__id__
        obj = self.objects[current_id]
        obj.mgobject.from_manim(obj.mobject)
        obj.is_sync = True
        self.scene.remove(obj.mobject)

        def mobject_redraw():
            return obj.mgobject.to_manim()

        obj.mobject = always_redraw(mobject_redraw)
        if add:
            self.scene.add(obj.mobject)

    def unsync(self, mgobject, add=True):
        current_id = mgobject.__id__
        obj = self.objects[current_id]
        obj.is_sync = False
        self.scene.remove(obj.mobject)
        obj.mobject = obj.mgobject.to_manim()
        if add:
            self.scene.add(obj.mobject)
```

The update function hangs on an empty mobject that is added to the scene before anything else, so the construction is recomputed before the synced objects redraw. A synced object is redrawn from its geometry every frame. `unsync` replaces it with a static copy that Manim animations can change. `sync` reads the geometry back from that copy and returns the object to redrawing.

In the final version, `sync` became `sync_to_manim`, `add` took `is_sync_to_manim`, and `updater[obj]` returned the object's current mobject.
