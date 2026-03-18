import numpy as np
from .curve import YieldCurve

class YieldCurveSimulator:
    def __init__(self, maturities, n_steps=100, seed=42):
        self.maturities = maturities
        self.n_steps = n_steps
        self.rng = np.random.default_rng(seed)
        self.curves = []

    def _base_shape(self, t):
        # Cycle through normal, flat, inverted
        phase = (t // (self.n_steps // 3)) % 3
        if phase == 0:  # Normal
            base = np.linspace(0.015, 0.045, len(self.maturities))
        elif phase == 1:  # Flat
            base = np.full(len(self.maturities), 0.03)
        else:  # Inverted
            base = np.linspace(0.045, 0.015, len(self.maturities))
        # Add smooth transition between phases
        alpha = (t % (self.n_steps // 3)) / (self.n_steps // 3)
        if phase == 1:
            base = (1 - alpha) * np.linspace(0.015, 0.045, len(self.maturities)) + alpha * np.full(len(self.maturities), 0.03)
        elif phase == 2:
            base = (1 - alpha) * np.full(len(self.maturities), 0.03) + alpha * np.linspace(0.045, 0.015, len(self.maturities))
        return base

    def simulate(self):
        for t in range(self.n_steps):
            base = self._base_shape(t)
            noise = self.rng.normal(0, 0.0015, len(self.maturities))
            yields = base + noise
            curve = YieldCurve(self.maturities, yields)
            self.curves.append(curve)
        return self.curves
