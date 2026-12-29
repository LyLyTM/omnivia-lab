"""Print the 7 census tables for the OMNIVIA abstract."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from omnivia_lab import core


def pct(fr, digits=2):
    return f"{float(fr) * 100:.{digits}f}%"


print("== 1. Score 4.48/5 as exact fractions ==")
print(f"share of scale: {core.score_fraction_of_max()} = "
      f"{pct(core.score_fraction_of_max())}")
deficit, share = core.score_deficit()
print(f"deficit: {deficit} points = {pct(share)} of scale")
lo, hi = core.score_rounding_interval()
print(f"rounding interval: [{float(lo)}, {float(hi)})")

print("\n== 2. Distributions all averaging exactly 4.48 ==")
for label, dist in core.distribution_examples():
    parts = ", ".join(f"{float(s):.1%} x {float(v):.2f}"
                      for v, s in dist)
    print(f"{label}: {parts} -> mean {float(core.mean_of(dist)):.2f}")

print("\n== 3. Bounds the mean does imply ==")
print(f"integer scores -> share of 5s >= "
      f"{pct(core.min_perfect_share_integer_scores())}")
for t in (4, 3, 0):
    print(f"share scoring <= {t}: at most "
          f"{pct(core.max_share_at_or_below(t))} (Markov on deficit)")

print("\n== 4. 80 ms control step ==")
print(f"steps/s: {core.steps_per_second()} = "
      f"{float(core.steps_per_second())}")
print(f"steps/min: {core.steps_per(60)}, steps/hour: "
      f"{core.steps_per(3600)}")
mean, worst = core.quantization_wait_ms()
print(f"toy quantization wait: mean {mean} ms, worst {worst} ms "
      f"(before compute)")

print("\n== 5. Talker weights vs 10 GB VRAM ==")
for name, bpp in (("INT8", 1), ("BF16", 2)):
    print(f"{name}: {core.weights_gb(bpp)} GB = "
          f"{pct(core.vram_share(bpp))} of VRAM, headroom "
          f"{core.vram_headroom_gb(bpp)} GB")
plo, phi = core.params_rounding_interval_b()
print(f"'3B' rounding: [{float(plo)}B, {float(phi)}B) -> INT8 "
      f"weights {float(plo)}-{float(phi)} GB")

print("\n== 6. Toy compute and precision ==")
print(f"toy dense Talker: {core.toy_dense_flops_per_second()/1e9:.0f} "
      f"GFLOP/s at 12.5 steps/s (Thinker size unstated)")
for sd in (0.5, 1.0):
    print(f"turns to certify > 4.40 at sd={sd}: "
          f"{core.toy_turns_to_certify(4.4, sd)} (turn count unstated)")

print("\n== 7. Tandem coverage ==")
for lat in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)):
    print(f"Thinker latency {float(lat)}s = "
          f"{float(core.steps_per(lat))} Talker control steps of "
          f"backchannel cover")
