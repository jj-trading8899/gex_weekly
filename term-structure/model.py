"""Analytics behind the term-structure page (standard library only).

Units, checked against TradeEcho's own dollar feed on 2026-12-22:
  row gamma  = shares dealers trade per $1 move  -> x spot^2 x 0.01 = dollars per 1% move
  row vex    = $M per 1.00 (100 points) of implied vol -> / 100 = $M per vol point
The ratio vex / gamma at a strike gives that strike's implied vol, so every saved snapshot carries a vol smile.
Everything measured from history is walk-forward: a date only ever uses earlier outcomes.
"""
import datetime as dt
import math
import statistics

RATE = 0.04                 # financing rate used in the option formulas
HORIZON = 5                 # sessions ahead for the longer range and the level odds
LIVE_SINCE = "2026-12-22"   # first close published with this model; the live record counts from here
RANGE_PRIOR = {70: 1.04, 90: 1.645}      # normal-distribution multiples, before history exists
RANGE_PRIOR_N = 20
BETA_PRIOR = -0.6           # vol points per +1% in the stock, before history exists
MIN_WARMUP = 8              # sessions of history before a date counts in the track record
FLIP_DAYS = 3
FLAT = 0.05                 # |net| under 5% of the gross board = balanced
HOLIDAYS = {dt.date.fromisoformat(x) for x in (
    "2026-11-26", "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31",
    "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24")}

HALF_DAYS = {"2026-12-24", "2027-11-26"}     # 1 pm ET close


# ---------- calendar ----------
def day(s):
    return dt.date.fromisoformat(s)


def is_session(d):
    return d.weekday() < 5 and d not in HOLIDAYS


def add_sessions(d, n):
    while n:
        d += dt.timedelta(1)
        n -= is_session(d)
    return d


def sessions_between(a, b):
    n = 0
    while a < b:
        a += dt.timedelta(1)
        n += is_session(a)
    return n


def third_friday(y, m):
    first = dt.date(y, m, 1)
    d = first + dt.timedelta((4 - first.weekday()) % 7 + 14)
    return d if is_session(d) else d - dt.timedelta(1)


def next_opex(after):
    y, m = after.year, after.month
    while True:
        d = third_friday(y, m)
        if d > after:
            return d
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


# ---------- option maths ----------
def npdf(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def unit_gamma(s, k, iv, t):
    sd = iv * math.sqrt(t)
    return npdf((math.log(s / k) + RATE * t + sd * sd / 2) / sd) / (s * sd)


def parse_rows(v, snap_date):
    """{expiry: [(strike, gamma, vex $M, open interest or None)]}"""
    out = {}
    for r in v["rows"]:
        e = f"{snap_date.year}-{r[0]}"
        if e < snap_date.isoformat():      # Dec -> Jan
            e = f"{snap_date.year + 1}-{r[0]}"
        out.setdefault(e, []).append((float(r[1]), r[2], r[3], r[4] if len(r) > 4 else None))
    return out


def _polyfit(pts, deg):
    """Weighted least squares, pts = [(x, y, w)] -> coefficients, constant first."""
    n = deg + 1
    a = [[sum(w * x ** (i + j) for x, _, w in pts) for j in range(n)] + [sum(w * y * x ** i for x, y, w in pts)]
         for i in range(n)]
    return _solve(a)


def _solve(a):
    n = len(a)
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p] = a[p], a[i]
        if abs(a[i][i]) < 1e-15:
            return None
        for r in range(n):
            if r != i:
                f = a[r][i] / a[i][i]
                a[r] = [x - f * y for x, y in zip(a[r], a[i])]
    return [a[i][n] / a[i][i] for i in range(n)]


def strike_vol(s, k, g, v, t):
    """Implied vol at a strike. Vanna x spot / gamma = spot^2 x (ln(K/S) - rate x t + iv^2 t / 2) / iv, solved for iv."""
    x, ratio = math.log(k / s) - RATE * t, v * 1e6 / g / (s * s)
    iv = x / ratio
    for _ in range(12):
        if not 0.02 < iv < 5:
            return None
        iv = 0.5 * iv + 0.5 * (x + iv * iv * t / 2) / ratio
    return iv


def smile(s, rows, t):
    """Robust smile (atm vol, slope, curvature) in log-moneyness, from the vex / gamma ratio per strike."""
    top = max((abs(r[1]) for r in rows), default=0)
    pts = []
    for k, g, v, *_ in rows:
        x = math.log(k / s)
        if not 0.012 <= abs(x) <= 0.16 or abs(g) < max(60, 0.004 * top) or abs(v) < 0.03:
            continue
        iv = strike_vol(s, k, g, v, t)
        if iv and 0.08 < iv < 2.5:
            pts.append((x, iv, abs(g)))
    if len(pts) < 4:
        return None
    med = statistics.median(p[1] for p in pts)
    pts = [p for p in pts if abs(p[1] / med - 1) < 0.6]
    if len(pts) < 4:
        return None
    lo, hi = min(p[0] for p in pts), max(p[0] for p in pts)
    deg = 2 if len(pts) >= 7 and lo < -0.02 and hi > 0.02 else 1 if lo < 0 < hi else 0
    w = [p[2] for p in pts]
    for _ in range(4):
        c = _polyfit([(x, y, ww) for (x, y, _), ww in zip(pts, w)], deg)
        if c is None:
            return None
        res = [abs(y - sum(cc * x ** i for i, cc in enumerate(c))) for x, y, _ in pts]
        mad = 1.4826 * statistics.median(res) + 1e-4
        w = [p[2] / max(1, r / (1.5 * mad)) ** 2 for p, r in zip(pts, res)]
    c = c + [0.0] * (3 - len(c))
    return tuple(c) if 0.08 < c[0] < 2.5 else None


def smile_at(c, x):
    x = max(-0.13, min(0.13, x))
    return min(max(c[0] + c[1] * x + c[2] * x * x, 0.6 * c[0]), 2.2 * c[0])


def total_var(atm, today, target):
    """Implied variance of the return from today to the target date, interpolated between listed expiries."""
    z = sorted(((day(e) - today).days, s * s * (day(e) - today).days / 365) for e, s in atm.items() if day(e) > today)
    if not z:
        return None
    n = (target - today).days
    if n <= z[0][0]:
        return z[0][1] * n / z[0][0]
    for (a, va), (b, vb) in zip(z, z[1:]):
        if a <= n <= b:
            return va + max(0.0, vb - va) * (n - a) / (b - a)
    return z[-1][1] * n / z[-1][0]


# ---------- one ticker on one date ----------
class Snap:
    """Everything read off one ticker's snapshot on its own (no history)."""

    def __init__(self, date, t, v):
        self.date, self.t, self.v = date, t, v
        self.s = float(v["spot"])
        self.rows = parse_rows(v, date)
        self.sums = v["sums"]
        self.opex = next_opex(date).isoformat()
        self.opex2 = next_opex(day(self.opex)).isoformat()
        self.usd = self.s * self.s * 0.01 / 1e6          # gamma -> $M per 1% move
        self.smiles = {e: c for e, r in self.rows.items() if (c := smile(self.s, r, max(1, (day(e) - date).days) / 365))}
        self.atm_fit = {e: c[0] for e, c in self.smiles.items() if (day(e) - date).days >= 2} or \
                       {e: c[0] for e, c in self.smiles.items()}
        te = {e: x for e, x in (v.get("atmIv") or {}).items() if x and day(e) > date}
        self.atm_te = te or None
        self.atm = te or self.atm_fit
        self.through = [e for e in sorted(self.rows) if date.isoformat() < e <= self.opex]

    def iv_days(self, n, atm=None):
        """Annualised at-the-money vol for about n calendar days."""
        w = total_var(atm or self.atm, self.date, self.date + dt.timedelta(n))
        return math.sqrt(w * 365 / n) if w else None

    def net(self, e):
        return self.sums[e][0] * self.usd if e in self.sums else None

    def vex_pt(self, e):
        return self.sums[e][1] / 100 if e in self.sums else None      # $M per vol point

    def gross(self, e):
        return sum(abs(r[1]) for r in self.rows.get(e, [])) * self.usd

    def reprice(self, e, s1, d1, smile1):
        """This snapshot's positions in expiry e, revalued at a later spot, date and smile: {strike: gamma}."""
        t0, t1 = max(1, (day(e) - self.date).days) / 365, max(1, (day(e) - d1).days) / 365
        c0 = self.smiles.get(e) or (self.iv_days(8), 0, 0)
        c1 = smile1 or c0
        out = {}
        for k, g, *_ in self.rows.get(e, []):
            i0 = smile_at(c0, math.log(k / self.s))
            i1 = smile_at(c1, math.log(k / s1))
            g0 = unit_gamma(self.s, k, i0, t0)
            stable = g0 * self.s * self.s * i0 * math.sqrt(t0) > 0.02 * self.s   # far strikes: too small to divide by
            out[k] = g / g0 * unit_gamma(s1, k, i1, t1) if stable else g
        return out


def recent_move(px, lam=0.9):
    """Recency-weighted average absolute daily move (fraction). px = [(session index, close)]."""
    ch = [abs(b / a - 1) / math.sqrt(max(1, j - i)) for (i, a), (j, b) in zip(px, px[1:])]
    if len(ch) < 3:
        return 0.02
    w = [lam ** (len(ch) - 1 - j) for j in range(len(ch))]
    return max(0.005, sum(a * b for a, b in zip(w, ch)) / sum(w))


# ---------- history ----------
class History:
    """All snapshots up to a build date, with walk-forward ranges, odds and signal."""

    def __init__(self, hist):
        self.start = day(hist[0][0])
        self.snaps, self.px = {}, {}
        for d, tick in hist:
            dd = day(d)
            i = sessions_between(self.start, dd)
            for t, v in tick.items():
                if "error" in v:
                    continue
                self.snaps[i, t] = Snap(dd, t, v)
                self.px.setdefault(t, []).append((i, float(v["spot"])))
        self.close = {(t, i): p for t, l in self.px.items() for i, p in l}
        self.now = sessions_between(self.start, day(hist[-1][0]))
        self.obs = {}
        for (i, t), sn in self.snaps.items():
            rec = recent_move([p for p in self.px[t] if p[0] <= i])
            u_iv, u = {}, {}
            for h in (1, HORIZON):
                w = total_var(sn.atm, sn.date, add_sessions(sn.date, h))
                iv = math.sqrt(w) if w else rec * 1.25 * math.sqrt(h)
                if h == 1:                                    # one-day quotes are noisy: use ~3-day vol per session
                    iv = (sn.iv_days(3) or rec * 1.25 * math.sqrt(252)) / math.sqrt(252)
                u_iv[h], u[h] = iv, math.sqrt(iv * rec * 1.25 * math.sqrt(h))
            fut = [self.close[t, j] for j in range(i + 1, i + 1 + HORIZON) if (t, j) in self.close]
            self.obs[i, t] = {
                "u": u, "u_iv": u_iv, "rec": rec, "iv8": sn.iv_days(8),
                "r": {h: (self.close[t, i + h] / sn.s - 1 if (t, i + h) in self.close else None) for h in (1, HORIZON)},
                "fut": fut if i + HORIZON <= self.now and len(fut) >= 4 else None}
        self._k, self._beta, self._odds = {}, {}, {}

    # --- ranges ---
    def k(self, i, h, p):
        """Range multiple known at session i (outcomes up to and including i)."""
        if (i, h, p) not in self._k:
            z = sorted(abs(o["r"][h]) / o["u"][h] for (j, _), o in self.obs.items() if j + h <= i and o["r"][h] is not None)
            q = RANGE_PRIOR[p]
            if z:
                pos = (len(z) - 1) * p / 100
                f = int(pos)
                qv = z[f] + (z[min(f + 1, len(z) - 1)] - z[f]) * (pos - f)
                q = (qv * len(z) + RANGE_PRIOR[p] * RANGE_PRIOR_N) / (len(z) + RANGE_PRIOR_N)
            self._k[i, h, p] = q
        return self._k[i, h, p]

    def half_width(self, i, t, h, p):
        return self.k(i, h, p) * self.obs[i, t]["u"][h]

    # --- spot / vol link ---
    def beta(self, i, t):
        """Vol points per +1% move in the stock, from day pairs known at session i, shrunk to the pooled slope."""
        if (i, t) not in self._beta:
            def slope(ps):
                if len(ps) < 8:
                    return None
                mx, my = (sum(c) / len(ps) for c in zip(*ps))
                sxx = sum((x - mx) ** 2 for x, _ in ps)
                return sum((x - mx) * (y - my) for x, y in ps) / sxx if sxx else None
            pairs = {}
            for (j, tt), o in self.obs.items():
                nx = self.obs.get((j + 1, tt))
                if j + 1 <= i and nx and o["r"][1] is not None:
                    a, b = self.snaps[j, tt], self.snaps[j + 1, tt]
                    d = (b.iv_days(8, b.atm_fit) or 0) - (a.iv_days(8, a.atm_fit) or 0)
                    if abs(d) < 0.12:                      # leaves out earnings resets
                        pairs.setdefault(tt, []).append((o["r"][1], d))
            pool = slope([p for l in pairs.values() for p in l])
            pool = BETA_PRIOR if pool is None else pool
            own, n = slope(pairs.get(t, [])), len(pairs.get(t, []))
            own = pool if own is None else own
            self._beta[i, t] = min(0.0, (own * n + pool * 20) / (n + 20))
        return self._beta[i, t]

    def signal(self, i, t, e=None):
        """(board, vol effect, both) in $M per 1% move, for one expiry (default: this month's opex)."""
        sn = self.snaps[i, t]
        e = e or sn.opex
        if e not in sn.sums:
            return None
        g = sn.net(e)
        v = sn.vex_pt(e) * self.beta(i, t)
        return g, v, g + v

    def nearer(self, i, t):
        """Board plus vol effect summed over the expiries before this month's opex ($M per 1%)."""
        return sum(sg[2] for e in self.snaps[i, t].through if e != self.snaps[i, t].opex and (sg := self.signal(i, t, e)))

    def conflict(self):
        """Next-day move / implied when the opex board adds to moves but everything through opex nets to damping."""
        x = [abs(o["r"][1]) / o["u_iv"][1] for (i, t), o in self.obs.items() if o["r"][1] is not None
             and (sg := self.signal(i, t)) and sg[2] < 0 < sg[2] + self.nearer(i, t)]
        return {"n": len(x), "ratio": round(sum(x) / len(x), 2) if x else None}

    # --- odds of a close beyond a level within HORIZON sessions ---
    def _bins(self):
        if not hasattr(self, "_b"):
            self._b = []
            for (i, t), o in self.obs.items():
                if not o["fut"]:
                    continue
                sn, hi, lo, seen = self.snaps[i, t], max(o["fut"]), min(o["fut"]), set()
                for e in sn.through:
                    for k, *_ in sn.rows[e]:
                        if k in seen or abs(k / sn.s - 1) > 0.15 or abs(k / sn.s - 1) <= 0.003:
                            continue
                        seen.add(k)
                        up = k > sn.s
                        z = abs(math.log(k / sn.s)) / o["u"][HORIZON]
                        if z < 4:
                            self._b.append((i, t, z, (hi > k) if up else (lo < k)))
        return self._b

    @staticmethod
    def _basis(z):
        """Distance only: the same odds up and down. Side terms only learned the sample's downtrend and scored worse."""
        return (1.0, math.sqrt(z), z)

    def odds_fit(self, i):
        if i not in self._odds:
            cells = {}
            for q in range(1, 40):                       # starting estimate, worth 10 strikes per tenth of a move
                z = q / 10
                p = min(0.97, 2 * (1 - ncdf(1.1 * z)))
                cells[round(z, 1)] = [10.0, 10.0 * p]
            for j, _, z, thr in self._bins():
                if j + HORIZON <= i:
                    c = cells.setdefault(max(0.1, round(z, 1)), [0.0, 0.0])
                    c[0] += 1
                    c[1] += thr
            b = [0.0] * 3
            for _ in range(25):
                a = [[(1e-2 if r == c else 0.0) for c in range(3)] + [-1e-2 * b[r]] for r in range(3)]
                for z, (n, y) in cells.items():
                    x = self._basis(z)
                    p = 1 / (1 + math.exp(-max(-30, min(30, sum(p * q for p, q in zip(b, x))))))
                    w = n * p * (1 - p) + 1e-9
                    for r in range(3):
                        a[r][3] += x[r] * (y - n * p)
                        for c in range(3):
                            a[r][c] += w * x[r] * x[c]
                step = _solve(a)
                b = [p + q for p, q in zip(b, step)]
                if max(map(abs, step)) < 1e-7:
                    break
            self._odds[i] = b
        return self._odds[i]

    def odds(self, i, t, k):
        """Chance (0-1) of at least one close beyond strike k in the next HORIZON sessions."""
        s = self.snaps[i, t].s
        z = min(4.0, max(0.05, abs(math.log(k / s)) / self.obs[i, t]["u"][HORIZON]))
        x = sum(p * q for p, q in zip(self.odds_fit(i), self._basis(z)))
        return min(0.97, max(0.02, 1 / (1 + math.exp(-x))))

    # --- track record, walk-forward ---
    def record(self):
        live = sessions_between(self.start, day(LIVE_SINCE))
        out = {"ranges": {}, "signal": {}, "odds": []}
        for lab, i0 in (("replay", MIN_WARMUP), ("live", live)):
            rg = {}
            for h in (1, HORIZON):
                tests = [(i, t, o["r"][h]) for (i, t), o in self.obs.items() if i >= i0 and o["r"][h] is not None]
                rg[h] = {"n": len(tests), **{p: round(100 * sum(abs(r) <= self.half_width(i, t, h, p) for i, t, r in tests)
                                                     / len(tests)) if tests else None for p in (70, 90)}}
            out["ranges"][lab] = rg
            a, d = [], []
            for (i, t), o in self.obs.items():
                sg = self.signal(i, t)
                if i >= (0 if lab == "replay" else i0) and o["r"][1] is not None and sg:
                    (a if sg[2] < 0 else d).append(abs(o["r"][1]) / o["u_iv"][1])
            mean = lambda x: round(sum(x) / len(x), 2) if x else None
            out["signal"][lab] = {"amp": mean(a), "nAmp": len(a), "damp": mean(d), "nDamp": len(d)}
        said = {}
        for i, t, z, thr in self._bins():
            if i >= MIN_WARMUP + HORIZON:
                x = sum(p * q for p, q in zip(self.odds_fit(i), self._basis(min(4, max(0.05, z)))))
                p = 1 / (1 + math.exp(-x))
                c = said.setdefault(min(4, int(p * 5)), [0, 0.0, 0])
                c[0] += 1; c[1] += p; c[2] += thr
        out["conflict"] = self.conflict()
        out["odds"] = [[round(100 * c[1] / c[0]), round(100 * c[2] / c[0]), c[0]] for _, c in sorted(said.items())]
        return out


def flip_zone(H, i, t):
    """TradeEcho's flip over the last FLIP_DAYS snapshots, as a zone: it moves too much to use as a line."""
    fl = [x for j in range(i - FLIP_DAYS - 1, i + 1) if (j, t) in H.snaps
          and (x := (H.snaps[j, t].v.get("kl") or {}).get("flipPoint")) is not None][-FLIP_DAYS:]
    if not fl:
        return None
    s, mid = H.snaps[i, t].s, statistics.median(fl)
    lo, hi = min(min(fl), mid * 0.996), max(max(fl), mid * 1.004)
    return {"mid": mid, "lo": lo, "hi": hi, "wide": (hi - lo) / s > 0.03,
            "pos": "below" if s < lo else "above" if s > hi else "in"}


def split_change(H, i, t):
    """Change in the board since the previous snapshot ($M per 1%), in three parts that add up:
    price (price, time and vol acting on the same positions), new (positions added or cut at the same strikes),
    window (strikes entering or leaving the +/-25% range TradeEcho sends)."""
    prev = max((j for (j, tt) in H.snaps if tt == t and j < i), default=None)
    if prev is None:
        return None
    a, b = H.snaps[prev, t], H.snaps[i, t]
    e = b.opex
    if (day(e) - b.date).days < 4 and b.opex2 in a.rows and b.opex2 in b.rows:
        e = b.opex2        # this close to expiry the strikes near spot are too sensitive to split: use the next opex
    if e not in a.rows or e not in b.rows:
        return None
    rep = a.reprice(e, b.s, b.date, b.smiles.get(e))
    was, now = {r[0]: r[1] * a.usd for r in a.rows[e]}, {r[0]: r[1] * b.usd for r in b.rows[e]}
    both = set(was) & set(now)
    diff = {k: now[k] - rep[k] * b.usd for k in both}
    oi0, oi1 = {r[0]: r[3] for r in a.rows[e]}, {r[0]: r[3] for r in b.rows[e]}
    c1, t1 = b.smiles.get(e) or (b.iv_days(8), 0, 0), max(1, (day(e) - b.date).days) / 365
    for k in both:                            # new positions cannot exceed what the change in open interest allows
        if oi0[k] is not None and oi1[k] is not None:
            cap = abs(oi1[k] - oi0[k]) * 100 * unit_gamma(b.s, k, smile_at(c1, math.log(k / b.s)), t1) * b.usd
            diff[k] = max(-cap, min(cap, diff[k]))
    top = max(diff, key=lambda k: abs(diff[k])) if diff else None
    new = sum(diff.values())
    price = sum(now[k] - was[k] for k in both) - new
    w0, w1 = sum(was.values()), sum(now.values())
    return {"from": a.date.isoformat(), "e": e, "was": w0, "now": w1, "price": price, "new": new, "window": w1 - w0 - price - new,
            "top": [top, diff[top]] if top is not None else None}
