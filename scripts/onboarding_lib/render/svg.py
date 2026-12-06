"""Data-driven SVG figures. Colours come from CSS classes (site.css), never inline styles."""
from __future__ import annotations

from ..text import h
from .core import Ctx


def value_competence_map(ctx: Ctx, title_id: str = "map-title") -> str:
    """The map: value-chain substeps across, competence domains down, example targets as marks."""
    s = ctx.site
    left, right, top = 232, 948, 78
    gap, row_h = 8, 46
    n = len(s.stages)
    col_w = (right - left - gap * (len(s.tiers) - 1)) / n
    col_x: dict[str, float] = {}
    x = left
    tier_spans = []
    for t in s.tiers:
        start = x
        for sid in t["stages"]:
            col_x[sid] = x
            x += col_w
        tier_spans.append((t, start, x))
        x += gap
    doms = s.comp["domains"]
    height = top + row_h * len(doms) + 50

    out = [f'<svg class="fig-map" viewBox="0 0 960 {height}" role="group" aria-labelledby="{title_id}">'
           f'<title id="{title_id}">Grid of the {n} substeps in the life of a medicine against the {len(doms)} competence domains, '
           f'with the illustrative targets from our two examples</title>']
    for t, x0, x1 in tier_spans:
        out.append(f'<a href="{h(ctx.href(s.u_tier(t["id"])))}"><rect class="m-tier" x="{x0:.1f}" y="0" width="{x1 - x0:.1f}" height="26" rx="4"></rect>'
                   f'<text class="m-tier-t" x="{x0 + 8:.1f}" y="18">{h(t["name"])}</text></a>')
    for st in s.stages:
        cx = col_x[st["id"]] + col_w / 2
        out.append(f'<a href="{h(ctx.href(s.u_stage(st["id"])))}"><title>Substep {st["order"]}: {h(st["display_name"])}</title>'
                   f'<rect class="m-num-hit" x="{col_x[st["id"]]:.1f}" y="32" width="{col_w:.1f}" height="28"></rect>'
                   f'<text class="m-num" x="{cx:.1f}" y="51" text-anchor="middle">{st["order"]}</text></a>')
    for ri, d in enumerate(doms):
        y = top + ri * row_h
        out.append(f'<a href="{h(ctx.href(s.u_domain(d["id"])))}"><text class="m-row-t" x="{left - 12}" y="{y + row_h / 2 + 4:.1f}" text-anchor="end">{h(d["name"])}</text></a>')
        for st in s.stages:
            out.append(f'<rect class="m-cell" x="{col_x[st["id"]] + 1.5:.1f}" y="{y + 1.5:.1f}" width="{col_w - 3:.1f}" height="{row_h - 3}" rx="3"></rect>')
    row_of = {d["id"]: i for i, d in enumerate(doms)}
    for ex in s.examples:
        sid = ex["anchor"]["stages"][0]
        for t in ex["targets"]:
            dom = s.sub_by_id[t["subarea"]]["domain"]
            cx = col_x[sid] + col_w / 2
            cy = top + row_of[dom] * row_h + row_h / 2 + 7
            comp = s.comp_by_key[(t["subarea"], t["slug"])]
            label = f'{ex["short_name"]}: {comp["name"]}, illustrative L{t["today"]} to L{t["target"]}'
            out.append(f'<a href="{h(ctx.href(s.u_comp(t["subarea"], t["slug"])))}"><title>{h(label)}</title>'
                       f'<circle class="m-mark exk-{ex["kind"]}" cx="{cx:.1f}" cy="{cy:.1f}" r="8"></circle>'
                       f'<text class="m-mark-t" x="{cx:.1f}" y="{cy - 12:.1f}" text-anchor="middle">{t["today"]}→{t["target"]}</text></a>')
    y_axis = top + row_h * len(doms) + 32
    out.append(f'<text class="m-axis" x="{left}" y="{y_axis}">WHERE: substeps in the life of a medicine, in order</text>')
    out.append(f'<text class="m-axis" x="0" y="{top - 22}">WHAT: competence domains</text>')
    out.append("</svg>")
    return "".join(out)


def map_legend(ctx: Ctx) -> str:
    s = ctx.site
    items = []
    for ex in s.examples:
        st = s.stage_by_id[ex["anchor"]["stages"][0]]
        for t in ex["targets"]:
            comp = s.comp_by_key[(t["subarea"], t["slug"])]
            dom = s.domain_by_id[s.sub_by_id[t["subarea"]]["domain"]]
            items.append(
                f'<li class="legend-item exk-{ex["kind"]}"><span class="legend-dot" aria-hidden="true"></span>'
                f'<span>{ctx.a(s.u_example(ex["id"]), h(ex["short_name"]))} ({h(ex["kind_label"])}): '
                f'{ctx.a(s.u_comp(t["subarea"], t["slug"]), h(comp["name"]))} in {h(dom["name"])}, '
                f'from L{t["today"]} to L{t["target"]} (illustrative), anchored at substep {st["order"]}, '
                f'{ctx.a(s.u_stage(st["id"]), h(st["display_name"]))}.</span></li>'
            )
    return f'<ul class="legend">{"".join(items)}</ul>'


def four_cs_cycle(ctx: Ctx, current: str | None = None, uid: str = "cyc") -> str:
    s = ctx.site
    pos = [(180, 32), (296, 150), (180, 268), (64, 150)]
    w, hgt = 120, 44
    out = [f'<svg class="fig-cycle" viewBox="-8 -8 376 316" role="img" aria-labelledby="{uid}-t">'
           f'<title id="{uid}-t">The 4Cs as a cycle: Connections, Concepts, Concrete Practice, Conclusions</title>'
           f'<defs><marker id="{uid}-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           f'<path class="cyc-head" d="M0,0 L10,5 L0,10 z"></path></marker></defs>']
    arcs = ["M244,34 Q294,42 296,124", "M296,176 Q294,258 244,266", "M116,266 Q66,258 64,176", "M64,124 Q66,42 116,34"]
    for d in arcs:
        out.append(f'<path class="cyc-arc" d="{d}" marker-end="url(#{uid}-arrow)"></path>')
    out.append('<text class="cyc-center" x="180" y="148" text-anchor="middle">4Cs</text>'
               '<text class="cyc-center-sub" x="180" y="172" text-anchor="middle">one session</text>')
    for (cx, cy), c in zip(pos, s.ped["cs"]):
        is_cur = c["id"] == current
        aria = ' aria-current="page"' if is_cur else ""
        label = c["name"]
        out.append(f'<a href="{h(ctx.href(s.u_c4(c["id"])))}"{aria}><rect class="cyc-node{" is-current" if is_cur else ""}" x="{cx - w / 2}" y="{cy - hgt / 2}" width="{w}" height="{hgt}" rx="22"></rect>'
                   f'<text class="cyc-label{" is-current" if is_cur else ""}" x="{cx}" y="{cy + 5}" text-anchor="middle">{h(label)}</text></a>')
    out.append("</svg>")
    return "".join(out)


def bsc_radar(ctx: Ctx, levels: dict, title_id: str = "radar-title") -> str:
    """Radar of the mean level per domain: entry and the pharmacy BSc target.

    Same geometry as the radar in the PharmaExCo pack (CPDSE/curriculum-design): the axis carries
    the full L0-L5 scale, and the rings above L3 are dashed because the BSc does not reach them.
    """
    import math
    doms = ctx.site.comp["domains"]
    n = len(doms)
    cx = cy = 300.0
    radius, max_l, ceiling = 270.0, 5.0, 3

    def pt(i: int, value: float, r_extra: float = 0.0) -> tuple[float, float]:
        ang = -math.pi / 2 + 2 * math.pi * i / n
        r = radius * (value / max_l) + r_extra
        return cx + r * math.cos(ang), cy + r * math.sin(ang)

    def poly(values) -> str:
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(i, v) for i, v in enumerate(values)))

    out = [f'<svg class="radar" viewBox="-190 -105 980 810" role="img" aria-labelledby="{title_id}">',
           f'<title id="{title_id}">Radar of the mean level in each of the {n} domains: at entry, and the proposed pharmacy BSc target</title>']
    for ring in range(1, int(max_l) + 1):
        cls = "r-grid r-head" if ring > ceiling else "r-grid"
        out.append(f'<polygon class="{cls}" points="{poly([ring] * n)}"/>')
    for i in range(n):
        xb, yb = pt(i, ceiling)
        xo, yo = pt(i, max_l)
        out.append(f'<line class="r-grid" x1="{cx}" y1="{cy}" x2="{xb:.1f}" y2="{yb:.1f}"/>')
        out.append(f'<line class="r-grid r-head" x1="{xb:.1f}" y1="{yb:.1f}" x2="{xo:.1f}" y2="{yo:.1f}"/>')
    for key in ("target", "entry"):
        vals = [levels[d["id"]][key] for d in doms]
        out.append(f'<polygon class="r-area r-{key}" points="{poly(vals)}"/>')
        for i, v in enumerate(vals):
            x, y = pt(i, v)
            out.append(f'<circle class="r-dot r-{key}" cx="{x:.1f}" cy="{y:.1f}" r="6"/>')
    for ring in range(1, int(max_l) + 1):
        _x, y = pt(0, ring)
        out.append(f'<text class="r-ring{" r-head" if ring > ceiling else ""}" x="{cx + 8:.0f}" y="{y + 4:.0f}">L{ring}</text>')
    for i, d in enumerate(doms):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        ix, iy = pt(i, max_l, 36)
        out.append(f'<circle class="r-ico-bg" cx="{ix:.1f}" cy="{iy:.1f}" r="24"/>'
                   f'<use class="r-ico" href="#i-d-{h(d["id"])}" x="{ix - 14:.1f}" y="{iy - 14:.1f}" width="28" height="28"/>')
        x, y = pt(i, max_l, 72)
        anchor = "middle"
        if abs(math.cos(ang)) > 0.3:
            anchor = "start" if math.cos(ang) > 0 else "end"
        words = d["name"].split()
        lines, cur = [], ""
        for w in words:
            if cur and len(cur) + len(w) + 1 > 16:
                lines.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}".strip()
        lines.append(cur)
        y0 = y - (len(lines) - 1) * 10.5 + 6 + (0 if anchor != "middle" else (-16 if math.sin(ang) < 0 else 16))
        spans = "".join(f'<tspan x="{x:.1f}" dy="{0 if j == 0 else 21}">{h(t)}</tspan>' for j, t in enumerate(lines))
        out.append(f'<a href="{h(ctx.href(ctx.site.u_domain(d["id"])))}"><text class="r-axis" x="{x:.1f}" y="{y0:.1f}" text-anchor="{anchor}">{spans}</text></a>')
    out.append("</svg>")
    return "".join(out)


def level_track(names: list[str], entry: int, target: int) -> str:
    """A small L0-L5 track with the entry level and the BSc target of one sub-area."""
    x0, step, y = 9.0, 26.0, 11.0
    xs = [x0 + step * i for i in range(6)]
    label = (f"Entry level L{entry}{' ' + names[entry - 1] if entry else ' Not taught'}, "
             f"bachelor target L{target}{' ' + names[target - 1] if target else ' Not taught'}")
    ticks = "".join(f'<circle class="lt-tick{" lt-head" if i > 3 else ""}" cx="{x:.0f}" cy="{y:.0f}" r="2.5"/>' for i, x in enumerate(xs))
    climb = f'<line class="lt-climb" x1="{xs[entry]:.0f}" y1="{y:.0f}" x2="{xs[target]:.0f}" y2="{y:.0f}"/>' if target != entry else ""
    return (f'<svg class="level-track" viewBox="0 0 148 22" role="img" aria-label="{h(label)}">'
            f'<line class="lt-base" x1="{xs[0]:.0f}" y1="{y:.0f}" x2="{xs[5]:.0f}" y2="{y:.0f}"/>{ticks}{climb}'
            f'<circle class="lt-entry" cx="{xs[entry]:.0f}" cy="{y:.0f}" r="5.5"/>'
            f'<circle class="lt-target" cx="{xs[target]:.0f}" cy="{y:.0f}" r="5.5"/></svg>')


def life_wheel(ctx: Ctx, title_id: str = "wheel-title") -> str:
    """The life of a medicine as a wheel: one segment per substep, three phase tones, the loop back to the start.

    The motif is the stage wheel designed for the PharmaSchool concept site, redrawn here for the
    model's own substeps and in CPDSE colours. The gold inner ring is the data-science thread.
    """
    import math
    s = ctx.site
    c, r1, r2, r_thread = 360.0, 196.0, 306.0, 168.0
    n = len(s.stages)
    step, gap = 360.0 / n, 1.3

    def pt(r: float, a: float) -> tuple[float, float]:
        rad = math.radians(a)
        return c + r * math.sin(rad), c - r * math.cos(rad)

    def arc(r: float, a0: float, a1: float) -> str:
        (x0, y0), (x1, y1) = pt(r, a0), pt(r, a1)
        sweep = 1 if a1 > a0 else 0
        large = 1 if abs(a1 - a0) > 180 else 0
        return f"M{x0:.1f} {y0:.1f}A{r:.0f} {r:.0f} 0 {large} {sweep} {x1:.1f} {y1:.1f}"

    def sector(a0: float, a1: float) -> str:
        (xa, ya), (xb, yb), (xc, yc), (xd, yd) = pt(r2, a0), pt(r2, a1), pt(r1, a1), pt(r1, a0)
        return (f"M{xa:.1f} {ya:.1f}A{r2:.0f} {r2:.0f} 0 0 1 {xb:.1f} {yb:.1f}L{xc:.1f} {yc:.1f}"
                f"A{r1:.0f} {r1:.0f} 0 0 0 {xd:.1f} {yd:.1f}Z")

    out = [f'<svg class="wheel" viewBox="0 0 720 720" role="img" aria-labelledby="{title_id}">',
           f'<title id="{title_id}">The life of a medicine as a wheel of {n} substeps in {len(s.tiers)} phases, with a loop from the last substep back to the first</title>',
           "<defs>"]
    spans = []
    i = 0
    for k, t in enumerate(s.tiers, start=1):
        a0, a1 = i * step, (i + len(t["stages"])) * step
        spans.append((k, t, a0, a1))
        i += len(t["stages"])
        mid = (a0 + a1) / 2
        flip = 90 < mid < 270   # along the bottom the label runs the other way, so it stays upright
        d = arc(346, a1 - 3, a0 + 3) if flip else arc(330, a0 + 3, a1 - 3)
        out.append(f'<path id="wheel-ph{k}" d="{d}"/>')
    out.append("</defs>")
    out.append(f'<circle class="w-thread" cx="{c:.0f}" cy="{c:.0f}" r="{r_thread:.0f}"/>')
    idx = 0
    for k, t, a0, a1 in spans:
        out.append(f'<path class="w-arc" d="{arc(320, a0 + 2.5, a1 - 2.5)}"/>')
        out.append(f'<text class="w-phase"><textPath href="#wheel-ph{k}" startOffset="50%" text-anchor="middle">{h(t["name"].upper())}</textPath></text>')
        for sid in t["stages"]:
            st = s.stage_by_id[sid]
            b0, b1 = idx * step + gap / 2, (idx + 1) * step - gap / 2
            mx, my = pt((r1 + r2) / 2, (b0 + b1) / 2)
            nx, ny = pt(r_thread, (b0 + b1) / 2)
            # The name shows in the hub while the pointer or the keyboard focus is on the segment.
            lines, cur = [], ""
            for w in st["display_name"].split():
                if cur and len(cur) + len(w) + 1 > 19:
                    lines.append(cur)
                    cur = w
                else:
                    cur = f"{cur} {w}".strip()
            lines.append(cur)
            y0 = c + 14 - (len(lines) - 1) * 15
            name = "".join(f'<tspan x="{c:.0f}" dy="{0 if j == 0 else 30}">{h(t_)}</tspan>' for j, t_ in enumerate(lines))
            tip = (f'<g class="w-tip" aria-hidden="true"><text class="w-tip-k" x="{c:.0f}" y="{y0 - 34:.0f}" text-anchor="middle">'
                   f'SUBSTEP {st["order"]} · {h(t["name"].upper())}</text>'
                   f'<text class="w-tip-n" x="{c:.0f}" y="{y0:.0f}" text-anchor="middle">{name}</text></g>')
            out.append(f'<a class="w-seg w-p{k}" href="{h(ctx.href(s.u_stage(sid)))}" aria-label="{st["order"]}. {h(st["display_name"])}">'
                       f'<path d="{sector(b0, b1)}"/><text class="w-num" x="{mx:.1f}" y="{my + 8:.1f}" text-anchor="middle">{st["order"]}</text>{tip}</a>')
            out.append(f'<circle class="w-node" cx="{nx:.1f}" cy="{ny:.1f}" r="5"/>')
            idx += 1
    # the loop: from the last substep back to the first, across the top
    (tx, ty), (ux, uy), (vx, vy) = pt(338, 9.5), pt(347, 5.5), pt(329, 5.5)
    out.append(f'<path class="w-loop" d="{arc(338, 351, 368)}"/>')
    out.append(f'<path class="w-loop-head" d="M{ux:.1f} {uy:.1f}L{tx:.1f} {ty:.1f}L{vx:.1f} {vy:.1f}"/>')
    out.append('<g class="w-hub">')
    out.append(f'<text class="w-hub-t" x="{c:.0f}" y="{c - 26:.0f}" text-anchor="middle">The life</text>'
               f'<text class="w-hub-t" x="{c:.0f}" y="{c + 12:.0f}" text-anchor="middle">of a medicine</text>'
               f'<text class="w-hub-s" x="{c:.0f}" y="{c + 48:.0f}" text-anchor="middle">{n} substeps · {len(s.tiers)} phases</text>'
               f'<text class="w-hub-d" x="{c:.0f}" y="{c + 78:.0f}" text-anchor="middle">DATA SCIENCE IN EVERY STEP</text></g>')
    out.append("</svg>")
    return "".join(out)
