"""Exact-arithmetic census of the OMNIVIA abstract (arXiv:2612.45296).

Only numbers printed in the abstract are treated as data. Everything
derived is labelled as a bound, an implication, or a toy model.
Standard library only.
"""
from fractions import Fraction
import math

# --- Abstract data (submitted 2026-12-28) -------------------------------
AUTHORS = 20                     # Maxim Smolyakov and 19 others
TALKER_PARAMS_B = Fraction(3)    # 3B-parameter full-duplex speech model
CONTROL_STEP_MS = Fraction(80)   # interruption reaction control step
VRAM_GB = Fraction(10)           # single consumer RTX 3080, INT8 Talker
SCORE = Fraction(448, 100)       # 4.48 out of 5 per turn
SCORE_MAX = Fraction(5)          # Russian Full-Duplex-Bench-v2 adaptation
PIPELINES = 2                    # natural-dialogue + synthetic-dialogue data


def score_fraction_of_max():
    """4.48/5 as an exact fraction of the scale."""
    return SCORE / SCORE_MAX


def score_deficit():
    """Points below a perfect 5, and as a share of the scale."""
    deficit = SCORE_MAX - SCORE
    return deficit, deficit / SCORE_MAX


def score_rounding_interval():
    """True mean consistent with a printed 4.48 (2 dp rounding)."""
    half = Fraction(5, 1000)
    return SCORE - half, SCORE + half


def distribution_examples():
    """(label, [(score, share), ...]) all averaging exactly 4.48.

    Shows the mean alone does not identify the per-turn distribution:
    uniform 4.48, a 4/5 mix, a 3/5 mix, and a 0/5 mix are all
    compatible with the printed number.
    """
    return [
        ("uniform", [(SCORE, Fraction(1))]),
        ("4/5 mix", [(Fraction(5), Fraction(48, 100)),
                     (Fraction(4), Fraction(52, 100))]),
        ("3/5 mix", [(Fraction(5), Fraction(74, 100)),
                     (Fraction(3), Fraction(26, 100))]),
        ("0/5 mix", [(Fraction(5), Fraction(896, 1000)),
                     (Fraction(0), Fraction(104, 1000))]),
    ]


def mean_of(distribution):
    return sum(score * share for score, share in distribution)


def min_perfect_share_integer_scores():
    """If per-turn scores are integers, the share of 5s is at least
    48%: with share p of 5s the rest score at most 4, so the mean is
    at most 4 + p, and 4.48 forces p >= 0.48. The abstract does not
    say scores are integers, so this is conditional."""
    return SCORE - 4


def max_share_at_or_below(threshold):
    """Markov bound on the deficit: share of turns scoring at most
    `threshold` is at most deficit / (5 - threshold)."""
    deficit, _ = score_deficit()
    return deficit / (SCORE_MAX - threshold)


def steps_per_second():
    return Fraction(1000) / CONTROL_STEP_MS


def steps_per(duration_s):
    return steps_per_second() * duration_s


def quantization_wait_ms():
    """Toy model: an interruption arriving at a uniform random phase
    of the 80 ms control grid waits 40 ms on average, 80 ms worst
    case, before the next control step can react -- compute time on
    top of that is not stated in the abstract."""
    return CONTROL_STEP_MS / 2, CONTROL_STEP_MS


def weights_gb(bytes_per_param):
    """Nominal Talker weight size: 3B params at the given precision.
    INT8 = 1 byte/param, BF16 = 2 bytes/param (decimal GB)."""
    return TALKER_PARAMS_B * bytes_per_param


def vram_share(bytes_per_param):
    return weights_gb(bytes_per_param) / VRAM_GB


def vram_headroom_gb(bytes_per_param):
    return VRAM_GB - weights_gb(bytes_per_param)


def params_rounding_interval_b():
    """'3B' printed to one significant figure is consistent with
    [2.5B, 3.5B), so INT8 weights alone could be 2.5-3.5 GB."""
    return Fraction(25, 10), Fraction(35, 10)


def toy_dense_flops_per_second():
    """Toy model: a dense forward pass costs ~2 FLOPs per parameter
    per control step. 2 * 3B * 12.5 steps/s = 75 GFLOP/s for Talker
    alone, before audio encoders/decoders and the external Thinker,
    whose size the abstract does not state."""
    return 2 * float(TALKER_PARAMS_B) * 1e9 * float(steps_per_second())


def toy_turns_to_certify(threshold, sd):
    """Toy model: turns needed for a 95% CI half-width below the gap
    between 4.48 and `threshold`, given per-turn sd. The abstract
    states neither the turn count nor the spread, so the precision
    of 4.48 is unidentified from the abstract alone."""
    gap = float(SCORE) - threshold
    return math.ceil((1.96 * sd / gap) ** 2)


def thinker_steps_covered(thinker_latency_s):
    """Control steps Talker runs while Thinker prepares a reply:
    the tandem design hides Thinker latency behind backchannels,
    but the abstract gives no Thinker latency to plug in."""
    return steps_per(Fraction(thinker_latency_s).limit_denominator(1000))
