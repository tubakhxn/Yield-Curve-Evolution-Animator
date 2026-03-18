import numpy as np
from utils.simulation import YieldCurveSimulator
from utils.visualization import YieldCurveAnimator

MATURITIES = [1, 2, 5, 10, 20, 30]
N_STEPS = 90

if __name__ == "__main__":
    # 1. Simulate yield curves
    simulator = YieldCurveSimulator(MATURITIES, n_steps=N_STEPS, seed=2026)
    curves = simulator.simulate()

    # 2. Animate yield curve evolution
    animator = YieldCurveAnimator(curves, MATURITIES, interval=90, fade_steps=15)
    animator.animate()
