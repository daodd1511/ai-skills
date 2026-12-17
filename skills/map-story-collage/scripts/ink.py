"""Ink painter for people: light filled shapes with hand-inked outlines and hatching. Returns (gray, mask) like figures.Pic.

Dark ink survives the cut-out halftone untouched, so line work stays crisp on screen. Draw back to front: a filled shape
hides the ink behind it.
"""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

S = 2   # supersample


def spline(pts, n=8, closed=False):
    """Catmull-Rom curve through pts, one sample about every n px."""
    P = np.asarray(pts, float)
    P = np.vstack([P[-1:], P, P[:2]]) if closed else np.vstack([P[:1], P, P[-1:]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, max(2, int(np.hypot(*(p2 - p1)) / n)), endpoint=False):
            out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2])
    return np.array(out)


def circle(cx, cy, rx, ry=None, n=40, rot=0.0):
    """Ellipse outline points, rotated by rot radians."""
    ry = rx if ry is None else ry; c, s = math.cos(rot), math.sin(rot)
    return [(cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c)
            for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def along(o, d, a, b):
    """Point a px along unit direction d from o and b px across it, to the left of d."""
    return (o[0] + d[0] * a + d[1] * b, o[1] + d[1] * a - d[0] * b)


class Ink:
    """Picture w×h in drawing coordinates, drawn ox px to the right of a canvas w+ox wide."""

    def __init__(self, w, h, seed=1, ox=0):
        self.ox, self.w, self.h = ox, w + ox, h
        self.tone = Image.new("L", (self.w * S, h * S), 255); self.mask = Image.new("L", (self.w * S, h * S), 0)
        self.ink = Image.new("L", (self.w * S, h * S), 0)
        self.r = np.random.default_rng(seed)

    def _xy(self, q):
        return [((x + self.ox) * S, y * S) for x, y in q]

    def fill(self, pts, v, curve=True, mask=True):
        """Fill a closed shape with tone v (0 ink, 1 paper), hiding the ink behind it. Returns the outline points."""
        q = spline(pts, closed=True) if curve else np.asarray(pts, float)
        xy = self._xy(q)
        ImageDraw.Draw(self.tone).polygon(xy, fill=int(v * 255))
        if mask: ImageDraw.Draw(self.mask).polygon(xy, fill=255)
        ImageDraw.Draw(self.ink).polygon(xy, fill=0)
        return q

    def line(self, pts, w=6.0, curve=True, closed=False, taper=True, wobble=1.0, into=None):
        """Ink stroke through pts: w px wide, thinner at the ends when taper, with a slight hand wobble."""
        q = spline(pts, closed=closed) if curve and len(pts) > 2 else np.asarray(pts, float)
        if len(q) < 2: return
        L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        n = max(2, int(L[-1] / 2)); t = np.linspace(0, L[-1], n)
        x, y = np.interp(t, L, q[:, 0]), np.interp(t, L, q[:, 1])
        dx, dy = np.gradient(x), np.gradient(y); nn = np.hypot(dx, dy) + 1e-6
        noise = cv2.GaussianBlur(self.r.normal(0, 1, (1, n)).astype(np.float32), (0, 0), 6)[0] * 3 * wobble
        x, y = x - dy / nn * noise + self.ox, y + dx / nn * noise
        u = t / max(L[-1], 1)
        prof = np.clip(np.sin(np.pi * u) * 2.2, 0.35, 1) if taper and not closed else np.ones_like(u)
        prof = w * prof * (0.85 + 0.15 * np.cos(u * 9 + self.r.uniform(0, 6)))
        d = ImageDraw.Draw(into or self.ink)
        for i in range(n - 1):
            d.line([(x[i] * S, y[i] * S), (x[i + 1] * S, y[i + 1] * S)], fill=255, width=max(1, int(prof[i] * S)))
            r = prof[i] / 2; d.ellipse([(x[i] - r) * S, (y[i] - r) * S, (x[i] + r) * S, (y[i] + r) * S], fill=255)

    def shape(self, pts, v, w=6.5, curve=True, mask=True):
        """Filled shape with an inked outline."""
        q = self.fill(pts, v, curve, mask)
        self.line([tuple(p) for p in q], w, curve=False, closed=True, taper=False)
        return q

    def hatch(self, region, ang=45, gap=9, w=2.6, curve=True):
        """Parallel strokes at ang degrees, gap px apart, clipped to a closed region."""
        q = spline(region, closed=True) if curve else np.asarray(region, float)
        clip = Image.new("L", self.ink.size, 0); ImageDraw.Draw(clip).polygon(self._xy(q), fill=255)
        layer = Image.new("L", self.ink.size, 0)
        (x0, y0), (x1, y1) = q.min(0), q.max(0); c = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); R = np.hypot(x1 - x0, y1 - y0) / 2 + 10
        a = math.radians(ang); dv = np.array([math.cos(a), math.sin(a)]); nv = np.array([-dv[1], dv[0]])
        for k in np.arange(-R, R, gap):
            o = c + nv * (k + self.r.normal(0, 1.2))
            self.line([tuple(o - dv * R), tuple(o + dv * R)], w, curve=False, taper=False, wobble=0.4, into=layer)
        self.ink = Image.fromarray(np.maximum(np.asarray(self.ink), np.minimum(np.asarray(layer), np.asarray(clip))))

    def text(self, xy, s, font, size):
        """Ink text with its top-left corner at xy."""
        f = ImageFont.truetype(font, int(size * S))
        ImageDraw.Draw(self.ink).text(((xy[0] + self.ox) * S, xy[1] * S), s, fill=255, font=f)

    def done(self):
        tone = np.asarray(self.tone, np.float32) / 255; mask = np.asarray(self.mask, np.float32) / 255
        ink = cv2.GaussianBlur(np.asarray(self.ink, np.float32) / 255, (0, 0), 0.6 * S)
        g = cv2.resize(tone * (1 - ink), (self.w, self.h), interpolation=cv2.INTER_AREA)
        m = cv2.resize(np.maximum(mask, ink), (self.w, self.h), interpolation=cv2.INTER_AREA)
        return np.clip(g, 0, 1), np.clip(m, 0, 1)
