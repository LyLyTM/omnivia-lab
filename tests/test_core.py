import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from omnivia_lab import core


def test_score_fraction():
    assert core.score_fraction_of_max() == Fraction(112, 125)
    assert float(core.score_fraction_of_max()) == 0.896


def test_deficit():
    deficit, share = core.score_deficit()
    assert deficit == Fraction(13, 25)
    assert share == Fraction(13, 125)


def test_rounding_interval():
    lo, hi = core.score_rounding_interval()
    assert lo == Fraction(895, 200) and hi == Fraction(897, 200)
    assert lo / 5 == Fraction(179, 200)  # 89.5% of scale


def test_distributions_all_mean_448():
    for label, dist in core.distribution_examples():
        assert sum(s for _, s in dist) == 1, label
        assert core.mean_of(dist) == Fraction(112, 25), label


def test_min_perfect_integer():
    assert core.min_perfect_share_integer_scores() == Fraction(12, 25)


def test_markov_bounds():
    assert core.max_share_at_or_below(3) == Fraction(13, 50)   # 26%
    assert core.max_share_at_or_below(4) == Fraction(13, 25)   # 52%
    assert core.max_share_at_or_below(0) == Fraction(13, 125)  # 10.4%


def test_step_rate():
    assert core.steps_per_second() == Fraction(25, 2)
    assert core.steps_per(60) == 750
    assert core.steps_per(3600) == 45000


def test_quantization_wait():
    mean, worst = core.quantization_wait_ms()
    assert mean == 40 and worst == 80


def test_weights_int8():
    assert core.weights_gb(1) == 3
    assert core.vram_share(1) == Fraction(3, 10)
    assert core.vram_headroom_gb(1) == 7


def test_weights_bf16():
    assert core.weights_gb(2) == 6
    assert core.vram_share(2) == Fraction(3, 5)
    assert core.vram_headroom_gb(2) == 4


def test_int8_saving():
    saved = core.weights_gb(2) - core.weights_gb(1)
    assert saved == 3
    assert saved / core.VRAM_GB == Fraction(3, 10)


def test_params_rounding():
    lo, hi = core.params_rounding_interval_b()
    assert lo == Fraction(5, 2) and hi == Fraction(7, 2)
    assert hi / core.VRAM_GB == Fraction(7, 20)  # up to 35% of VRAM


def test_toy_flops():
    assert core.toy_dense_flops_per_second() == 75e9


def test_toy_certify():
    assert core.toy_turns_to_certify(4.4, sd=1.0) == 601
    assert core.toy_turns_to_certify(4.4, sd=0.5) == 151
    assert core.toy_turns_to_certify(4.0, sd=1.0) == 17


def test_thinker_steps():
    assert core.thinker_steps_covered(1) == Fraction(25, 2)
    assert core.thinker_steps_covered(2) == 25


def test_abstract_constants():
    assert core.AUTHORS == 20 and core.PIPELINES == 2
    assert core.CONTROL_STEP_MS == 80 and core.VRAM_GB == 10
