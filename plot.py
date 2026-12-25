"""Regenerate the report figures with Python, Matplotlib and a Chinese font."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

base = Path(__file__).resolve().parent
out = base / "figures"
out.mkdir(exist_ok=True)
fonts = {f.name for f in font_manager.fontManager.ttflist}
font = next((f for f in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei", "PingFang SC")
             if f in fonts), "DejaVu Sans")
ink, muted, teal, blue, amber = "#112f47", "#526878", "#007765", "#26629b", "#b64e1c"
plt.rcParams.update({"font.family": font, "font.size": 10, "text.color": ink,
                     "axes.labelcolor": ink, "xtick.color": ink, "ytick.color": ink,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#91a4ae", "axes.unicode_minus": False})

def table(filename):
    with (base / "data/main" / filename).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

d = {(r["kernel"], int(r["points"]), int(r["threads"])): r
     for r in table("summary.csv") if r["side"] == "96" and r["varying"] == "0"}
teams = [1, 2, 4, 8, 16]
cal = table("calibration_summary.csv")[-1]

def save(fig, name):
    fig.savefig(out / name, dpi=275, facecolor="white", bbox_inches="tight", pad_inches=.045)
    plt.close(fig)

def flow():
    fig, ax = plt.subplots(figsize=(7.6, 1.66))
    ax.set(xlim=(0, 10.6), ylim=(-.5, 3.5))
    ax.axis("off")
    for x, y, label, color in [
        (1, 1.5, "HPCG 网格\n筛选邻点", ink), (3.5, 1, "紧凑 CSR", blue),
        (6.55, 3, "上游逐行点乘", muted), (6.55, 2, "CSR 逐行点乘", blue),
        (6.55, 1, "行内 gather", amber), (6.55, 0, "平移检查及跨行 FMA", teal),
        (9.75, 1.5, "记录耗时\n核对每个 y[i]", ink)]:
        ax.text(x, y, label, ha="center", va="center", color=color,
                weight="bold", fontsize=10.7, linespacing=1.5)
    def path(points, color):
        x, y = zip(*points)
        ax.plot(x[:-1], y[:-1], color=color, lw=1.15)
        ax.annotate("", xy=points[-1], xytext=points[-2],
                    arrowprops=dict(arrowstyle="-|>", color=color, shrinkA=0, shrinkB=0, lw=1.15))
    path([(1,2.26),(1,3),(5.12,3)], muted)
    path([(1.95,1.45),(2.25,1.45),(2.25,1),(2.52,1)], blue)
    for i, color in enumerate([teal, amber, blue]):
        path([(4.4,1),(4.65,1),(4.65,i),(5.08 if i else 4.88,i)], color)
    for i, color in enumerate([teal, amber, blue, muted]):
        path([(8.18 if i==0 else 7.94,i),(8.47,i),(8.47,1.5),(8.71,1.5)], muted)
    save(fig, "flow.png")

def scaling():
    fig, ax = plt.subplots(figsize=(7.55, 2.65))
    x = np.arange(len(teams))
    for k, name, color, mark in [("ref", "上游", muted, "o"), ("csr", "普通 CSR", blue, "s"),
                                  ("gather", "行内 gather", amber, "^"), ("rows", "跨行 AVX2", teal, "D")]:
        m, lo, hi = (np.array([float(d[k,27,t][field]) for t in teams])
                     for field in ("ms", "q1_ms", "q3_ms"))
        ax.errorbar(x, m, yerr=(m-lo, hi-m), fmt=mark+"-", capsize=3, label=name,
                    color=color, lw=2 if k=="rows" else 1.45, markersize=5, elinewidth=1)
    ax.set(xticks=x, xticklabels=teams, xlabel="OpenMP 线程数", ylabel="单次耗时（ms）",
           ylim=(0, 38), yticks=[0, 5, 10, 15, 20, 25, 30, 35], xlim=(-.15,4.4))
    ax.annotate("1.56", (4, 1.56), xytext=(8, 0), textcoords="offset points", color=teal, va="center")
    ax.grid(axis="y", color="#dbe2e5", lw=.7)
    ax.set_axisbelow(True)
    ax.legend(ncol=2, loc="upper right", frameon=True, edgecolor="none", framealpha=1)
    save(fig, "scaling.png")

def roofline():
    fig, (ax, zoom) = plt.subplots(1,2,figsize=(7.65, 2.48), gridspec_kw={"width_ratios":[1.06,1]})
    fig.subplots_adjust(wspace=.27)
    bw, peak = (float(cal[field]) for field in ("triad_gbs", "fma_gflops"))
    ai = np.logspace(-1.15, 1.35, 500)
    for a in (ax, zoom):
        a.plot(ai, np.minimum(peak, bw * ai), color=blue, lw=1.6)
        a.grid(True, color="#dbe2e5", lw=.6)
        a.set_axisbelow(True)
        for p, marker, color in [(7, "o", teal), (19, "^", amber), (27, "s", ink)]:
            r = d["csr",p,16]
            x,y = float(r["csr_ai"]),float(r["gflops"])
            a.plot(x,y,marker, color=color, ms=6)
            if a == zoom:
                a.annotate(f"{p} 点",(x,y),xytext=({7:(-16,13),19:(-21,10),27:(5,-19)})[p],
                           textcoords="offset points",color=color)
        a.set_xlabel("算术强度（FLOP/B）")
    ax.set(xscale="log",yscale="log", xlim=(.07,22),ylim=(2,360),ylabel="吞吐（GFLOP/s）")
    ax.text(.11,166,"FMA %.1f GFLOP/s" % peak,color=blue,fontsize=9)
    ax.text(.45,6.8,"Triad %.2f GB/s" % bw,color=blue,fontsize=9)
    zoom.set(xlim=(.128,.164),ylim=(5,6.93),xticks=[.13,.14,.15,.16])
    zoom.text(.129,6.73,"CSR 局部放大",color=muted,fontsize=9)
    save(fig, "roofline.png")

if __name__ == "__main__":
    flow()
    scaling()
    roofline()
