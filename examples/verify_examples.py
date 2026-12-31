# Written with AI (Claude Opus 5.6), 2026-12-31. MIT license.
"""SPOILER: this file contains the hidden idea of both example problems.

shepherdess: she rolls a painted ball without slipping; the color is that of the point on top of the ball.
  We look for the angle/distance ratio on 800 evenings, refine it, then hide the last 300 evenings of the notebook and predict them.
token: a small 2x2x2 cube with turning faces.
  We try the 48 ways of giving a, b, c to three neighboring faces, and count the records that are explained.
"""
import csv, itertools, os, sys, time
import numpy as np

np.seterr(all="ignore")  # harmless matrix warnings on some Macs
HERE = os.path.dirname(os.path.abspath(__file__))


def notebook():
    rows = list(csv.reader(open(os.path.join(HERE, "shepherdess/carnet.csv"), encoding="utf-8")))[1:]
    heading = np.radians([float(r[1] or 0) for r in rows]); dist = np.array([float(r[2] or 0) for r in rows])
    names = sorted({r[3] for r in rows})
    return heading, dist, np.array([names.index(r[3]) for r in rows]), names


def top_point(heading, dist, ratio, n=None):
    """Point of the ball (in the ball's own frame) that is on top each evening; `ratio` may be an array."""
    k = np.atleast_1d(np.asarray(ratio, float)); n = n or len(heading)
    R = np.tile(np.eye(3), (len(k), 1, 1)); T = np.empty((n, len(k), 3))
    for i in range(n):
        if i:
            a = k * dist[i]; u = np.array([-np.cos(heading[i]), np.sin(heading[i]), 0.0])  # horizontal axis, at 90 degrees to the walk
            K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
            R = (np.eye(3) + np.sin(a)[:, None, None] * K + (1 - np.cos(a))[:, None, None] * (K @ K)) @ R
        T[i] = R[:, 2, :]
    return T.transpose(1, 0, 2)


def agreement(X, color):
    """Share of evenings whose nearest neighbor on the ball has the same color."""
    D = X @ X.T; np.fill_diagonal(D, -9)
    return float(np.mean(color[D.argmax(1)] == color))


def shepherdess():
    heading, dist, color, names = notebook(); start = time.time(); grid = np.arange(0.10, 3.0, 0.005)
    p = np.array([agreement(x, color[:800]) for x in top_point(heading, dist, grid, 800)]); best = grid[p.argmax()]
    print("shepherdess: %d evenings | scan on 800: best ratio %.3f, neighbor agreement %.2f, median elsewhere %.2f" % (len(color), best, p.max(), np.median(p)))
    for step, n in ((0.0005, 3000), (0.00005, 8000)):
        g = np.arange(best - 10 * step, best + 10.5 * step, step)
        best = g[int(np.argmax([agreement(x, color[:n]) for x in top_point(heading, dist, g, n)]))]
    X = top_point(heading, dist, best)[0]; near = np.argsort(-(X[-300:] @ X[:-300].T), 1)[:, :5]
    guess = np.array([np.bincount(color[:-300][v], minlength=len(names)).argmax() for v in near])
    pos = np.cumsum(np.c_[dist * np.sin(heading), dist * np.cos(heading)], 0)
    flat = np.array([np.argmin(((pos[:-300] - z) ** 2).sum(1)) for z in pos[-300:]])
    print("  300 hidden evenings: %.1f%% correct with the ball | %.1f%% with her position | %.1f%% most frequent color | %.0f s"
          % (100 * np.mean(guess == color[-300:]), 100 * np.mean(color[:-300][flat] == color[-300:]), 100 * np.bincount(color).max() / len(color), time.time() - start))
    return best, X, pos, color, names


def token():
    rows = list(csv.reader(open(os.path.join(HERE, "token/releves.csv"), encoding="utf-8")))[1:]; trips = [(r[1], r[2]) for r in rows]
    corners = [np.array(v) for v in itertools.product((-1, 1), repeat=3)]; stickers = [(v, ax) for v in corners for ax in range(3)]
    index = {(tuple(v), ax): i for i, (v, ax) in enumerate(stickers)}; face = np.array([2 * ax + (v[ax] > 0) for v, ax in stickers])

    def quarter_turn(ax, way):
        p = np.arange(24); b, c = [(1, 2), (2, 0), (0, 1)][ax]
        for i, (v, s) in enumerate(stickers):
            if v[ax] == 1:
                w = v.copy(); w[b], w[c] = -way * v[c], way * v[b]
                p[index[(tuple(w), {ax: ax, b: c, c: b}[s])]] = i
        return p

    def readable_squares(moves, lot):
        """For each of the 5 places, the squares of the cube that explain every code of `lot`."""
        seen = np.empty((len(lot), 24), int)
        for i, (ops, _) in enumerate(lot):
            state = np.arange(24)
            for o in ops: state = state[moves[o]]
            seen[i] = face[state]
        result = []
        for place in range(5):
            letters = [code[place] for _, code in lot]; ok = []
            for s in range(24):
                d = {}
                if all(d.setdefault(a, b) == b for a, b in zip(seen[:, s], letters)) and len(set(d.values())) == len(d) > 1: ok.append(s)
            result.append(ok)
        return result

    good = 0
    for faces in itertools.permutations(range(3)):
        for ways in itertools.product((1, -1), repeat=3):
            moves = {o: quarter_turn(f, w) for o, f, w in zip("abc", faces, ways)}
            if all(readable_squares(moves, trips[:150])) and all(readable_squares(moves, trips)): good += 1
    print("token: %d records | 48 cubes tried | %d explain every record at all 5 places (the same cube, seen from different sides)" % (len(trips), good))


if __name__ == "__main__":
    token(); shepherdess()
